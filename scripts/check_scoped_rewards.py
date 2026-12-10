"""Compare fixed reward rubrics on saved training reads and prespecified positive/negative controls."""

import argparse
from collections import Counter
import json
from pathlib import Path
from run_research import ROOT
from src.research.language import LanguageModel, local_endpoint
from src.research.reward import scoped_gain
from src.research.session import save_json


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("trace", type=Path)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    trace = json.loads(args.trace.read_text())
    bank = {e["evidence_id"]: e for e in trace["evidence"]}
    rows = []
    with local_endpoint() as url:
        model = LanguageModel(url, cache_dir=args.out / "llm-cache")
        old = []
        for step in trace["steps"]:
            new = [bank[i] for i in step["evidence_ids"]]
            score, why = scoped_gain(model, trace["query"], old, new, step["reward"], step["reward_reason"])
            rows.append(
                {
                    "step": step["step"],
                    "title": step["title"],
                    "old": step["reward"],
                    "new": score,
                    "why": why,
                }
            )
            old.extend(new)
        path = ROOT / "agent_outputs/overnight-20261209/trajectory-review/controls-id/controls.json"
        control = json.loads(path.read_text())["incremental_reward"]
        excerpt = control[0]["reason"].split("New source statement: ")[-1]
        e = {
            "evidence_id": 1,
            "paper_id": "W2201581102",
            "title": "Prioritized Experience Replay",
            "excerpt": excerpt,
        }
        controls = []
        for c in control:
            prior = [e] if c["prior_excerpts"] else []
            v, reason = scoped_gain(model, c["query"], prior, [e], c["assigned"], c["reason"])
            controls.append({"expected": c["expected"], "new": v, "why": reason})
    save_json(args.out / "comparison.json", {"query": trace["query"], "reads": rows, "controls": controls})
    print(Counter((r["old"], r["new"]) for r in rows), controls)


if __name__ == "__main__":
    main()
