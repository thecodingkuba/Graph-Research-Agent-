"""Check the local reviewer's decisions against two matched papers and their crossed controls."""

import argparse
from pathlib import Path
from types import SimpleNamespace
import pandas as pd
from run_research import ROOT
from src.research.language import LanguageModel, local_endpoint
from src.research.session import save_json
from src.research.quality import audit

QUESTIONS = [
    (
        "Which methods normalize stain color in histopathology images?",
        "Stain normalization methods for histopathology image analysis: A comprehensive review and experimental comparison",
    ),
    (
        "How are high-priority transitions sampled in experience replay for reinforcement learning?",
        "Prioritized Experience Replay",
    ),
]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", required=True, type=Path)
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data = pd.read_parquet(
        ROOT / "data/processed_50k/papers.parquet", columns=["title", "openalex_id", "abstract"]
    )
    corpus = SimpleNamespace(ids=data.openalex_id.tolist(), abstracts=data.abstract.tolist())
    rows = []
    with local_endpoint() as base:
        model = LanguageModel(base, cache_dir=args.out / "cache")
        for i, (q, _) in enumerate(QUESTIONS):
            for j, (_, t) in enumerate(QUESTIONS):
                e = data[data.title == t].iloc[0]
                state = {
                    "query": q,
                    "steps": [
                        {
                            "step": 1,
                            "title": t,
                            "picked": e.openalex_id,
                            "gap": q,
                            "shortlist": [{"id": e.openalex_id}],
                            "evidence_ids": [],
                            "bank_size_before": 0,
                        }
                    ],
                    "evidence": [],
                }
                graded = audit(state, corpus, model)["reads"][0]
                rows.append(
                    {
                        "question": q,
                        "title": t,
                        "expected": "direct" if i == j else "off-topic",
                        "assigned": graded["relevance"],
                        "note": graded["reason"],
                    }
                )
        row = data[data.title == "Prioritized Experience Replay"].iloc[0]
        exact = "In this paper we develop a framework for prioritizing experience, so as to replay important transitions more frequently, and therefore learn more efficiently."
        if exact not in row.abstract:
            raise ValueError("Control sentence differs from the source")
        ev = {"paper_id": row.openalex_id, "evidence_id": 1, "title": row.title, "excerpt": exact}
        rewards = []
        for q, old, expected in [
            (QUESTIONS[1][0], [], 2),
            (QUESTIONS[1][0], [ev], 0),
            (QUESTIONS[0][0], [], 0),
        ]:
            grade, why = model.judge(q, old, [dict(ev, evidence_id=len(old) + 1)])
            rewards.append(
                {
                    "query": q,
                    "prior_excerpts": len(old),
                    "expected": expected,
                    "assigned": grade,
                    "reason": why,
                }
            )
    save_json(args.out / "controls.json", {"paper_relevance": rows, "incremental_reward": rewards})
    print(
        "relevance",
        [(r["expected"], r["assigned"]) for r in rows],
        "reward",
        [(r["expected"], r["assigned"]) for r in rewards],
    )


if __name__ == "__main__":
    main()
