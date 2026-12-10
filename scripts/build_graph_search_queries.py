"""Find real scientific queries with an independently clicked source inside the 50k graph."""

from collections import defaultdict
import json
from pathlib import Path
import re

import pandas as pd
import pyarrow.parquet as pq
from build_search_training import COLUMNS, DATA, key, priority, tokens

REPORT = Path("agent_outputs/scaled-selector-20261209")
RUN = Path("runs/scaled_search_20261209")
# Keep the new end-to-end test's task families away from this small adaptation stage.
HOLDOUT = re.compile(
    r"quantiz|optical flow|graph explan|calibrat|entity link|learning.to.rank|click bias|position bias|odometr|prun|recommend|imput",
    re.I,
)
TOPIC = re.compile(
    r"neural|image|machine learning|deep learning|data mining|artificial intelligence|statistic|algorithm|natural language|model|cluster|network|vision|learning|regression|optimization|analysis|classif|dataset",
    re.I,
)
EXCLUDE = re.compile(
    r"exploit|malware|weapon|intrusion|attack|pathogen|virus|viral|toxin|cyber.physical|software vulnerab|privilege escalation|botnet|evasion|phishing",
    re.I,
)


def query_key(text):
    return " ".join(sorted(tokens(text)))


def main():
    p = pd.read_parquet(
        "data/processed_50k/papers.parquet",
        columns=["title", "openalex_id", "primary_topic", "primary_field"],
    )
    papers = {
        key(r.title): (r.openalex_id, r.primary_topic)
        for r in p.itertuples()
        if r.primary_field == "Computer Science" and not EXCLUDE.search(r.title)
    }
    held = {
        query_key(r["query"])
        for f in [Path("data_examples/research_overnight_20261209.json"), REPORT / "agent-queries.json"]
        for r in json.loads(f.read_text())
    }
    for split in ("train", "val", "test"):
        with (RUN / f"{split}.jsonl").open() as f:
            held.update(query_key(json.loads(l)["query"]) for l in f)
    candidates = []
    for path in sorted(DATA.glob("train-*.parquet")):
        for batch in pq.ParquetFile(path).iter_batches(batch_size=400, columns=COLUMNS):
            for r in batch.to_pylist():
                q = r["query"].strip()
                words = set(tokens(q))
                k = key(q)
                if (
                    not 4 <= len(words) <= 45
                    or query_key(q) in held
                    or not TOPIC.search(q)
                    or HOLDOUT.search(q)
                    or EXCLUDE.search(q)
                ):
                    continue
                docs = [(key(d["title"]), d["score"]) for d in r["candidates"] if d["score"] and d["title"]]
                hit = [papers[t] for t, _ in docs if t in papers]
                if not hit or any(
                    len(words & set(t.split())) / len(words | set(t.split())) > 0.65 for t, _ in docs
                ):
                    continue
                candidates.append((priority(k), q, hit))
    seen = set(held)
    used = set()
    groups = defaultdict(list)
    for _, q, hit in sorted(candidates):
        ids = {h[0] for h in hit}
        if query_key(q) in seen or ids & used:
            continue
        seen.add(query_key(q))
        used.update(ids)
        groups[hit[0][1]].append(dict(query=q, topic=hit[0][1], positive_papers=sorted(ids)))
    rows = []
    while len(rows) < 192 and any(groups.values()):
        for topic in sorted(groups):
            if groups[topic] and len(rows) < 192:
                rows.append(groups[topic].pop())
    (REPORT / "graph-train.json").write_text(json.dumps(rows, indent=2) + "\n")
    print("graph queries", len(rows), "topics", len({r["topic"] for r in rows}), flush=True)


if __name__ == "__main__":
    main()
