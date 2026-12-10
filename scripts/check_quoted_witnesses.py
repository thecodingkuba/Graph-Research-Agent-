"""Replay the delimiter correction while holding every original generated answer and first verdict fixed."""

import json
import os
import gzip
from collections import Counter, defaultdict

import torch
from cache_confirmatory_slates import RUN, OUT, read, dump
from confirmatory_statistics import compare
from score_confirmatory import read_gz
from src.research.answerability import load_answerability
from src.research.language import LanguageModel, local_endpoint
from src.research.trajectory_assessment import canonical_witness, verify_verdict
from pathlib import Path


def corrected_case(state, bank, grade, gold, model, ext, stats):
    items = {e["evidence_id"]: e for e in bank}
    stats["cases"] += 1
    supported = {c["text"] for c in grade["audit"]["claims"] if c["relevant"] and c["supported"]}
    old = {f["text"] for f in grade["released_answer"]["findings"]}
    selected = {items[i]["paper_id"] for f in grade["released_answer"]["findings"] for i in f["refs"]}
    orig = bool(grade["passed"] and selected & gold)
    new = set(selected)
    qual = bool(old)
    for g in grade["finding_grades"]:
        stats["judgments"] += 1
        sources = [items[i] for i in g["refs"]]
        if (
            not g.get("source_judge_direct")
            or g.get("witness_verified")
            or canonical_witness(g["witness"], sources) == g["witness"]
        ):
            continue
        stats["matched_after_delimiter_removal"] += 1
        verified = verify_verdict(
            state["query"],
            dict(direct=True, witness=g["witness"], reason=g["reason"]),
            sources,
            model,
            ext,
        )
        if verified["direct"] and g["text"] in supported and not grade["integrity_errors"]:
            stats["new_released_claims"] += 1
            qual = True
            new.update(s["paper_id"] for s in sources if verified["witness"] in s["excerpt"])
    passes = bool(qual and grade["plausible_read_fraction"] >= 0.75 and not grade["integrity_errors"])
    fixed = bool(passes and new & gold)
    stats["original_grounded"] += int(orig)
    stats["corrected_grounded"] += int(fixed)
    stats["original_ordinary"] += int(grade["passed"])
    stats["corrected_ordinary"] += int(passes)
    return orig, fixed


def main():
    os.environ["RESEARCH_RETRIEVAL"] = "grounded-v7"
    torch.set_num_threads(2)
    ext = load_answerability(Path.home() / ".cache/graph-research-agent/answerability")
    labels = {r["id"]: set(r["gold"]) for r in read(OUT / "external-queries.json")}
    groups = {r["id"]: r["group"] for r in read(OUT / "external-queries.json")}
    tables = defaultdict(Counter)
    paired = {}
    cases = {}
    with local_endpoint() as endpoint:
        model = LanguageModel(endpoint, cache_dir=RUN / "quote-fix-cache")
        for folder in ("external-traces", "secondary-external-traces"):
            for path in sorted((RUN / folder).glob("*.json.gz")):
                bundle = read_gz(path)
                q = bundle["query_id"]
                state = bundle["trace"]
                arm = bundle["arm"]
                for writer, bank in [
                    ("original", state["evidence"]),
                    ("repaired", bundle["writer_evidence"]),
                ]:
                    grade = bundle[writer]
                    section = arm + "/" + writer
                    orig, fixed = corrected_case(state, bank, grade, labels[q], model, ext, tables[section])
                    cases[bundle["job_id"] + "/" + writer] = dict(before=orig, after=fixed)
                    if folder == "external-traces":
                        paired.setdefault(section, {})[q] = int(fixed)
    contrast = compare(paired["wide-ppo/repaired"], paired["ranked/original"], groups)
    dump(OUT / "quote-fix-results.json", dict(conditions=tables, posthoc_primary_contrast=contrast))
    with gzip.open(OUT / "quote-fix-cases.json.gz", "wt") as f:
        json.dump(cases, f)


def corrected_repeats():
    os.environ["RESEARCH_RETRIEVAL"] = "grounded-v7"
    torch.set_num_threads(2)
    ext = load_answerability(Path.home() / ".cache/graph-research-agent/answerability")
    groups = {r["id"]: r["group"] for r in read(OUT / "external-queries.json")}
    labels = {r["id"]: set(r["gold"]) for r in read(OUT / "external-queries.json")}
    original = read_gz(OUT / "quote-fix-cases.json.gz")
    votes = defaultdict(dict)
    diagnostics = Counter()
    with local_endpoint() as endpoint:
        model = LanguageModel(endpoint, cache_dir=RUN / "quote-fix-cache")
        for path in sorted((RUN / "external-traces").glob("*.json.gz")):
            bundle = read_gz(path)
            arm, q, uid = bundle["arm"], bundle["query_id"], bundle["job_id"]
            for name, bank in (
                ("original", bundle["trace"]["evidence"]),
                ("repaired", bundle["writer_evidence"]),
            ):
                v = [int(original[uid + "/" + name]["after"])]
                for rep in (1, 2):
                    grade = read(RUN / "regrades" / f"{uid}-grade{rep}.json")[name]
                    _, fixed = corrected_case(
                        bundle["trace"], bank, grade, labels[q], model, ext, diagnostics
                    )
                    v.append(int(fixed))
                votes[arm + "/" + name][q] = v

    def aggregate(what, rep):
        return {q: int(sum(v) >= 2) if rep == 3 else v[rep] for q, v in votes[what].items()}

    effects = {
        k: compare(aggregate("wide-ppo/repaired", i), aggregate("ranked/original", i), groups)
        for i, k in enumerate(("original", "repeat1", "repeat2", "majority"))
    }
    split = sum(0 < sum(v) < 3 for d in votes.values() for v in d.values())
    dump(
        OUT / "quote-repeat-results.json",
        dict(paired=effects, cases=960, split=split, unanimous=960 - split),
    )
    with gzip.open(OUT / "quote-repeat-votes.json.gz", "wt") as fp:
        json.dump(votes, fp)


if __name__ == "__main__":
    import sys

    if "--repeats" in sys.argv:
        corrected_repeats()
    else:
        main()
