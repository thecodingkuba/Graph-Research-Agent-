"""Find passages worth checking within abstracts the agent actually opened."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import pandas as pd
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.research.session import save_json
from src.research.title_reranker import load_reranker


def passage_queue(trace, papers, ranker):
    """Rank adjacent source sentences, keeping one passage per paper in the review queue."""
    candidates = []
    seen = set()
    for step in trace["steps"]:
        paper_id = step["picked"]
        if paper_id in seen:
            continue
        seen.add(paper_id)
        paper = papers.loc[paper_id]
        if step["title"] != paper.title:
            raise ValueError(f"Recorded title differs from the corpus for {paper_id}")
        abstract = paper.abstract
        digest = hashlib.sha256(abstract.encode()).hexdigest()
        # Keep neighboring sentences together to preserve descriptions of methods and their results.
        boundaries = [
            0,
            *(m.end() for m in re.finditer(r"(?<=[.!?])\s+(?=[A-Z0-9])", abstract)),
            len(abstract),
        ]
        for i in range(len(boundaries) - 1):
            start, end = boundaries[i], boundaries[min(i + 2, len(boundaries) - 1)]
            while start < end and abstract[start].isspace():
                start += 1
            while end > start and abstract[end - 1].isspace():
                end -= 1
            if end == start:
                continue
            candidates.append(
                {
                    "paper_id": paper_id,
                    "title": paper.title,
                    "read_step": step["step"],
                    "start": start,
                    "end": end,
                    "abstract_sha256": digest,
                    "excerpt": abstract[start:end],
                }
            )
    scores = ranker.scores(trace["query"], [p["title"] + " " + p["excerpt"] for p in candidates])
    ordered = sorted(
        zip(candidates, scores, strict=True),
        key=lambda pair: (-pair[1], pair[0]["paper_id"], pair[0]["start"]),
    )
    selected, used = [], set()
    for item, score in ordered:
        if item["paper_id"] in used:
            continue
        used.add(item["paper_id"])
        selected.append({**item, "passage_score": score})
        if len(selected) == 3:
            break
    return {"query": trace["query"], "unique_abstracts_read": len(seen), "passages_for_review": selected}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("traces", nargs="+", type=Path)
    parser.add_argument("--papers", type=Path, default=ROOT / "data/processed_50k/papers.parquet")
    parser.add_argument(
        "--model", type=Path, default=Path.home() / ".cache/graph-research-agent/title-reranker"
    )
    args = parser.parse_args()
    torch.set_num_threads(3)
    papers = pd.read_parquet(args.papers, columns=["openalex_id", "title", "abstract"]).set_index(
        "openalex_id", verify_integrity=True
    )
    ranker = load_reranker(args.model)
    for path in args.traces:
        trace = json.loads(path.read_text())
        result = passage_queue(trace, papers, ranker)
        save_json(path.with_name("passages-for-review.json"), result)


if __name__ == "__main__":
    main()
