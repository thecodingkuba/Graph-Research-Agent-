"""Prepare query and paper-disjoint scientific search slates from the pinned SciRepEval release."""

import argparse
import collections
import hashlib
import json
import random
import re
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq

REVISION = "781d35d1bf87253b3dcd0fadcb82bfbee9c244f1"
DATA = Path.home() / ".cache/graph-research-agent/scirepeval-781d35d"
OUT = Path("runs/scaled_search_20261209")
TOPICS = {
    "computing": r"algorithm|computer|machine learning|neural|database|information retrieval|artificial intelligence|data mining|deep learning|computer vision|software|semantic|image classification|language model|clustering|dataset|multimodal|recommendation system|robot",
    "mathematics": r"mathemat|statistic|optimization|probabili|sampling|regression|bayesian|stochastic|algebra|theorem|time series|numerical|differential equation",
    "physical-sciences": r"solar|quantum|optical|photon|galax|astronom|cosmolog|thermodynamic|superconduct|gravit|fluid dynamics|spectroscop|electron|magnetic",
    "engineering": r"engineering|manufactur|sensor|traffic|construction|structural|material|transport|wireless|architecture|mechanical|energy storage|electric|concrete|hydraulic|polymer",
    "environment": r"climate|environment|ecolog|carbon|ocean|forest|renewable|rainfall|water quality|biodiversity|agricultur|ecosystem|soil|urban|drought|sustainab",
    "human-sciences": r"education|teaching|school|student|social|economic|psycholog|attention|cogniti|working memory|literacy|housing|consumer|language learning|behavio|perception",
}
TOPICS = {k: re.compile(p, re.I) for k, p in TOPICS.items()}
WORD = re.compile(r"[^\W_]+")
COLUMNS = ["query", *("candidates.list.item." + f for f in ("doc_id", "title", "score"))]


def tokens(s):
    return WORD.findall(s.casefold())


def key(s):
    return " ".join(tokens(s))


def priority(s):
    return hashlib.sha256(s.encode()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data", type=Path, default=DATA)
    p.add_argument("--out", type=Path, default=OUT)
    p.add_argument("--corpus", type=Path, default=Path("data/processed_50k/papers.parquet"))
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    excluded_titles = {key(t) for t in pd.read_parquet(args.corpus, columns=["title"]).title.fillna("")}
    known_queries = set()
    for f in (
        Path("data_examples/research_overnight_20261209.json"),
        Path("agent_outputs/scaled-selector-20261209/agent-queries.json"),
    ):
        known_queries.update(" ".join(sorted(tokens(r["query"]))) for r in json.loads(f.read_text()))
    banned_ids = set()
    manifest = {
        "dataset": "allenai/scirepeval",
        "revision": REVISION,
        "configuration": "search",
        "splits": {},
    }
    for split, orig, max_n, shard_count in (
        ("test", "evaluation", 3000, 1),
        ("val", "validation", 3200, 3),
        ("train", "train", 48000, 14),
    ):
        paths = sorted(args.data.glob(f"{orig}-*.parquet"))
        if len(paths) != shard_count:
            raise ValueError(f"Expected {shard_count} upstream {orig} shards; found {len(paths)}")
        groups = collections.defaultdict(list)
        counts = collections.Counter()
        seen = set()
        for path in paths:
            for batch in pq.ParquetFile(path).iter_batches(batch_size=256, columns=COLUMNS):
                for row in batch.to_pylist():
                    counts["source"] += 1
                    q = row["query"].strip()
                    qtokens = tokens(q)
                    qkey = " ".join(sorted(qtokens))
                    domain = next((k for k, pat in TOPICS.items() if pat.search(q)), None)
                    if not domain or not 3 <= len(qtokens) <= 80 or qkey in known_queries or qkey in seen:
                        continue
                    docs = row["candidates"]
                    if len(docs) != 10 or any(not d["title"] or not d["doc_id"] for d in docs):
                        continue
                    positives = [d for d in docs if d["score"] > 0]
                    if not 0 < len(positives) < 10:
                        continue
                    titles = [key(d["title"]) for d in docs]
                    if len(set(titles)) != 10 or len({d["doc_id"] for d in docs}) != 10:
                        continue
                    if any(
                        t in excluded_titles or d["doc_id"] in banned_ids
                        for t, d in zip(titles, docs, strict=True)
                    ):
                        continue
                    words = set(qtokens)
                    if any(len(words & set(t.split())) / len(words | set(t.split())) >= 0.85 for t in titles):
                        continue
                    seen.add(qkey)
                    # The release can put clicked papers first. An independent shuffle removes this shortcut.
                    docs = sorted(docs, key=lambda d: priority("order|" + qkey + "|" + d["doc_id"]))
                    groups[domain].append((priority(qkey), {"query": q, "domain": domain, "documents": docs}))
        for g in groups.values():
            g.sort(key=lambda pair: pair[0], reverse=True)
        selected = []
        while len(selected) < max_n and any(groups.values()):
            for domain in sorted(groups):
                if groups[domain] and len(selected) < max_n:
                    selected.append(groups[domain].pop()[1])
        random.Random(224).shuffle(selected)
        ids = {d["doc_id"] for r in selected for d in r["documents"]}
        titles = {key(d["title"]) for r in selected for d in r["documents"]}
        keys = {" ".join(sorted(tokens(r["query"]))) for r in selected}
        assert not keys & known_queries and not ids & banned_ids and not titles & excluded_titles
        excluded_titles.update(titles)
        banned_ids.update(ids)
        known_queries.update(keys)
        path = args.out / f"{split}.jsonl"
        with path.open("w") as out:
            for r in selected:
                out.write(json.dumps(r, ensure_ascii=False) + "\n")
        manifest["splits"][split] = {
            "source_queries": counts["source"],
            "queries": len(selected),
            "unique_papers": len(ids),
            "pairs": len(selected) * 10,
            "topics": dict(collections.Counter(r["domain"] for r in selected)),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        }
        print(split, manifest["splits"][split], flush=True)
    (args.out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
