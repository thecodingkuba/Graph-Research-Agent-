"""Freeze scientific queries, source-disjoint training splits and the external citation graph before testing."""

import collections, hashlib, json, re
from pathlib import Path
import pandas as pd
import pyarrow.parquet as pq
from build_search_training import DATA, COLUMNS, key
from prepare_litsearch_study import CACHE

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "agent_outputs/confirmatory-20261209"
RUN = ROOT / "runs/confirmatory-20261209"
OLD = ROOT / "agent_outputs/scaled-selector-20261209"
EXCLUDE = re.compile(
    r"exploit|malware|weapons?|gunfire|bombs?|intrusion|attacks?|pathogens?|virolog|virus|viral|toxin|cyber.?physical|software vulnerab|privilege escalation|botnet|evasion|phishing|backdoors?|adversarial|poisoning|jailbreak|surveillance|antivirus|bioweapon|lethal|synthesi[sz].{0,15}(?:genes?|DNA)|vulnerabilit|terroris|deanonym|fake news|disinformation|hate speech|biosecurity|firearm|ransomware|explosiv",
    re.I,
)


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def norm(s):
    return " ".join(sorted(key(s).split()))


def dump(p, obj):
    p.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def external():
    RUN.mkdir(exist_ok=True, parents=True)
    dest = RUN / "litsearch"
    dest.mkdir(exist_ok=True)
    papers = (
        pd.concat(
            [pd.read_parquet(p) for p in sorted(CACHE.glob("corpus_clean-*.parquet"))], ignore_index=True
        )
        .sort_values("corpusid")
        .reset_index(drop=True)
    )
    ann = pd.concat(
        [pd.read_parquet(p) for p in sorted(CACHE.glob("corpus_s2orc-*.parquet"))], ignore_index=True
    )
    papers = (
        papers.merge(ann, on="corpusid", validate="one_to_one")
        .sort_values("corpusid")
        .reset_index(drop=True)
    )
    assert len(papers) == 64183
    papers["openalex_id"] = ["S2:" + str(n) for n in papers.corpusid]
    missing_year = int(papers.year.isna().sum())
    papers["year"] = papers.year.fillna(2024).astype(int)
    papers["abstract"] = papers.abstract.fillna("")
    papers["title"] = papers.title.fillna("")
    eligible = set(papers.loc[papers.abstract.str.strip().ne(""), "corpusid"])
    allids = set(papers.corpusid)
    ind = {x: i for i, x in enumerate(papers.corpusid)}
    edges = [
        (ind[s], ind[d])
        for s, refs in zip(papers.corpusid, papers.references)
        for d in refs
        if d in allids and s != d
    ]
    import numpy as np

    np.save(dest / "edges.npy", np.array(edges, dtype=np.int64).T)
    papers.drop(columns="references").to_parquet(dest / "papers.parquet", index=False)
    native = pd.read_parquet(ROOT / "data/processed_50k/papers.parquet", columns=["title"])
    banned = {key(t) for t in native.title.dropna()}
    prior = set()
    for split in ["train", "val", "test"]:
        with (ROOT / f"runs/scaled_search_20261209/{split}.jsonl").open() as f:
            for line in f:
                row = json.loads(line)
                prior.add(norm(row["query"]))
                if split == "train":
                    banned.update(key(d["title"]) for d in row["documents"])
    for f in [
        OLD / "graph-train.json",
        OLD / "agent-queries.json",
        ROOT / "data_examples/research_overnight_20261209.json",
    ]:
        prior.update(norm(r["query"]) for r in json.loads(f.read_text()))
    queries = pd.read_parquet(CACHE / "query.parquet")
    title = {r.corpusid: key(r.title) for r in papers.itertuples()}
    targets = set()
    seen = set()
    kept = []
    exclude = collections.Counter()
    for i, row in enumerate(queries.itertuples()):
        gold = set(map(int, row.corpusids))
        targets.update(title[g] for g in gold if g in title)
        q = row.query.strip()
        k = norm(q)
        if EXCLUDE.search(q) or any(EXCLUDE.search(title.get(g, "")) for g in gold):
            why = "topic filter"
        elif not gold or not gold <= eligible:
            why = "missing readable target"
        elif k in seen or k in prior:
            why = "duplicate query"
        elif any(title[g] in banned for g in gold):
            why = "previous training or native corpus title"
        else:
            seen.add(k)
            kept.append(
                dict(
                    id=f"L{i:03}",
                    query=q,
                    gold=sorted("S2:" + str(x) for x in gold),
                    origin=row.query_set,
                    specificity=int(row.specificity),
                    quality=int(row.quality),
                )
            )
            continue
        exclude[why] += 1
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    for q in kept:
        for x in q["gold"]:
            a, b = sorted((find(q["gold"][0]), find(x)))
            parent[b] = a
    groups = collections.defaultdict(list)
    for q in kept:
        q["group"] = find(q["gold"][0])
        groups[q["group"]].append(q)
    selected = [min(rows, key=lambda r: digest("rep-224|" + r["id"])) for rows in groups.values()]
    chosen = sorted(selected, key=lambda r: digest("trial-224|" + r["group"]))[:240]
    for i, q in enumerate(chosen):
        q["full_index"] = i
    dump(OUT / "external-queries.json", kept)
    dump(
        OUT / "full-agent-manifest.json",
        [dict(id=r["id"], query=r["query"], seed=i % 3, group=r["group"]) for i, r in enumerate(chosen)],
    )
    dump(
        OUT / "corpus-audit.json",
        dict(
            upstream_questions=len(queries),
            eligible=len(kept),
            independent_target_groups=len(groups),
            full_agent=len(chosen),
            excluded=dict(exclude),
            paper_count=len(papers),
            readable=len(eligible),
            citations=len(edges),
            imputed_years=missing_year,
            source="https://huggingface.co/datasets/princeton-nlp/LitSearch/tree/9573fb284a1026c998df47024b888a163f0f0e25",
            origins=dict(collections.Counter(r["origin"] for r in kept)),
        ),
    )
    print((OUT / "corpus-audit.json").read_text(), flush=True)
    return targets, prior | {norm(q) for q in queries["query"]}


def native(targets, prior):
    p = pd.read_parquet(
        ROOT / "data/processed_50k/papers.parquet",
        columns=["title", "openalex_id", "primary_field", "primary_topic", "abstract"],
    )
    old_targets = {
        pid for r in json.loads((OLD / "graph-train.json").read_text()) for pid in r["positive_papers"]
    }
    names = collections.defaultdict(list)
    for r in p.itertuples():
        t = key(r.title)
        if (
            r.primary_field == "Computer Science"
            and isinstance(r.abstract, str)
            and r.abstract.strip()
            and t not in targets
            and r.openalex_id not in old_targets
            and not EXCLUDE.search(r.title)
        ):
            names[t].append((r.openalex_id, r.primary_topic))
    hit = {k: v[0] for k, v in names.items() if len(v) == 1}
    candidates = []
    for path in sorted(DATA.glob("train-*.parquet")):
        for batch in pq.ParquetFile(path).iter_batches(batch_size=512, columns=COLUMNS):
            for row in batch.to_pylist():
                q = row["query"].strip()
                k = norm(q)
                words = set(k.split())
                if not 3 <= len(words) <= 50 or k in prior or EXCLUDE.search(q):
                    continue
                positives = [key(d["title"]) for d in row["candidates"] if d["score"] > 0 and d["title"]]
                gold = [hit[t] for t in positives if t in hit]
                if not gold or any(
                    len(words & set(t.split())) / len(words | set(t.split())) >= 0.7 for t in positives
                ):
                    continue
                candidates.append((digest("native|" + k), k, q, gold))
    used = set()
    seen = set()
    rows = []
    for _, k, q, gold in sorted(candidates):
        ids = {v[0] for v in gold}
        if k in seen or ids & used:
            continue
        used |= ids
        seen.add(k)
        val = digest("val|" + sorted(ids)[0])[:2] < "26"
        rows.append(
            dict(
                id="N" + str(len(rows)),
                query=q,
                gold=sorted(ids),
                topic=gold[0][1],
                split="val" if val else "train",
            )
        )
    dump(OUT / "native-source-queries.json", rows)
    print("native", dict(collections.Counter(r["split"] for r in rows)), flush=True)


if __name__ == "__main__":
    native(*external())
