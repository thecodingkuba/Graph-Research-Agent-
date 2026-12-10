"""Independent local QASPER reader validation against human answers and paragraph evidence."""

from collections import Counter
import hashlib
import json
import re
import string
import tarfile
import requests
from pathlib import Path
import gzip

import numpy as np
import torch
from cache_confirmatory_slates import OUT, RUN, dump, read
from confirmatory_statistics import compare, by_group
from prepare_confirmatory_queries import EXCLUDE
from src.research.answerability import load_answerability
from src.research.fulltext import read_paper

URL = "https://qasper-dataset.s3.us-west-2.amazonaws.com/qasper-test-and-evaluator-v0.3.tgz"
SPEC = dict(
    dataset=URL,
    design="Independent reading-component study after the primary agent test. QASPER v0.3 official test split. Both arms start with the same paper already selected. Neither full-text answer generation across multiple papers nor graph discovery is evaluated here.",
    inclusion="All safe questions in papers with nonempty abstracts and body paragraphs having at least one human reference expressible as a nonempty extractive or free-form text answer. Exclude papers and questions flagged by the existing topic filter. Omit flagged body paragraphs. Exclude purely yes/no and unanswerable questions because the existing extractive reader emits text spans. No exclusions based on scores or answer location.",
    method="The same frozen RoBERTa SQuAD2 reader extracts from the abstract in both arms. The expanded arm also reads three body paragraphs ranked solely on the question by within-paper BM25 (k1=1.2, b=.75), then picks the span with the largest answer-vs-null margin, abstaining at margin <=0. No model training or gold feedback. The query and source passages are the only inference inputs.",
    outcome="Primary endpoint is best-reference normalized token F1 against human text answers, paired within question and averaged within paper before averaging papers equally. One two-sided paired sign-flip test and a 20,000 paper-cluster bootstrap 95% interval. Secondary exact match, coverage and human supporting-paragraph hit. Evidence hit counts exact normalized human paragraphs, among questions with matched textual evidence in the original paper. Record coverage. This is a separate benchmark family.",
)


def clean(s):
    s = s.lower().translate(str.maketrans("", "", string.punctuation))
    return " ".join(re.sub(r"\b(a|an|the)\b", " ", s).split())


def f1(a, b):
    a = clean(a).split()
    b = clean(b).split()
    if not a or not b:
        return float(a == b)
    shared = sum((Counter(a) & Counter(b)).values())
    return 2 * shared / (len(a) + len(b))


def main():
    torch.set_num_threads(3)
    spec = OUT / "fulltext-protocol.json"
    if spec.exists() and read(spec) != SPEC:
        raise ValueError("Changed QASPER protocol")
    dump(spec, SPEC)
    pkg = RUN / "qasper-test-v0.3.tgz"
    if not pkg.exists():
        with requests.get(URL, stream=True, timeout=(15, 120)) as response:
            response.raise_for_status()
            with pkg.with_suffix(".part").open("wb") as fp:
                for block in response.iter_content(1 << 20):
                    fp.write(block)
        pkg.with_suffix(".part").replace(pkg)
    with tarfile.open(pkg) as t:
        members = [
            m for m in t.getmembers() if m.isfile() and "test" in m.name and m.name.endswith(".json")
        ]
        assert len(members) == 1
        papers = json.load(t.extractfile(members[0]))
    extractor = load_answerability(Path.home() / ".cache/graph-research-agent/answerability")
    rows = {}
    groups = {}
    exclusions = Counter()
    for ip, (pid, paper) in enumerate(papers.items()):
        title = paper["title"]
        abstract = paper["abstract"]
        if not abstract or EXCLUDE.search(title):
            exclusions["unsafe title or missing abstract"] += len(paper["qas"])
            continue
        ps = list(
            dict.fromkeys(
                p.strip()
                for s in paper["full_text"]
                for p in s["paragraphs"]
                if p.strip() and not EXCLUDE.search(p)
            )
        )
        if not ps:
            exclusions["no readable paragraphs"] += len(paper["qas"])
            continue
        for qa in paper["qas"]:
            q = qa["question"]
            uid = qa["question_id"]
            if EXCLUDE.search(q):
                exclusions["topic-filtered question"] += 1
                continue
            refs = []
            ev = set()
            for annotation in qa["answers"]:
                ans = annotation["answer"]
                if ans["unanswerable"] or ans["yes_no"] is not None:
                    continue
                text = (
                    ", ".join(ans["extractive_spans"])
                    if ans["extractive_spans"]
                    else ans["free_form_answer"]
                )
                if text and clean(text):
                    refs.append(text)
                    ev.update(" ".join(p.split()).casefold() for p in ans["evidence"] if p)
            if not refs:
                exclusions["no human textual answer"] += 1
                continue
            out = read_paper(q, abstract, ps, extractor)
            norm = lambda s: " ".join(s.split()).casefold()
            matched = {i for i, p in [(-1, abstract), *enumerate(ps)] if norm(p) in ev}
            score = {}
            for arm, opens in [("abstract", [-1]), ("expanded", out["opened"])]:
                a = out[arm]["answer"]
                idx = out[arm]["passage"]
                score[arm] = dict(
                    f1=max(f1(a, r) for r in refs),
                    exact=int(any(clean(a) == clean(r) for r in refs)),
                    emitted=int(bool(a)),
                    evidence=int(bool(matched & set(opens))) if matched else None,
                    passage=idx,
                    span_offset=out[arm]["start"],
                    answer_sha256=hashlib.sha256(a.encode()).hexdigest(),
                )
            rows[uid] = score
            groups[uid] = pid
        if ip % 50 == 0:
            print("papers", ip, "questions", len(rows), flush=True)
    comparison = compare(
        {k: v["expanded"]["f1"] for k, v in rows.items()},
        {k: v["abstract"]["f1"] for k, v in rows.items()},
        groups,
    )
    summary = {}
    for arm in ("abstract", "expanded"):
        summary[arm] = {}
        for m in ("f1", "exact", "emitted", "evidence"):
            v = {k: item[arm][m] for k, item in rows.items() if item[arm][m] is not None}
            g = by_group(v, groups)
            summary[arm][m] = dict(mean=float(np.mean(list(g.values()))), questions=len(v), papers=len(g))
    dump(
        OUT / "fulltext-results.json",
        dict(
            dataset_sha256=hashlib.sha256(pkg.read_bytes()).hexdigest(),
            upstream_papers=len(papers),
            upstream_questions=sum(len(r["qas"]) for r in papers.values()),
            exclusions=dict(exclusions),
            summary=summary,
            primary={
                k: v
                for k, v in comparison.items()
                if k not in ("simultaneous_ci", "disagreement_upper_98_33")
            },
        ),
    )
    with gzip.open(OUT / "fulltext-per-query.json.gz", "wt") as fp:
        json.dump({k: dict(paper=groups[k], **r) for k, r in rows.items()}, fp)


if __name__ == "__main__":
    main()
