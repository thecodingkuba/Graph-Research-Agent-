"""Apply one frozen audit to all completed development traces, including earlier attempts."""

import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import time
from collections import Counter
import pandas as pd
from run_research import ROOT
from src.research.language import LanguageModel, local_endpoint
from src.research.quality import audit, navigation, problems
from src.research.session import save_json


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path)
    p.add_argument("--expect", type=int, default=0)
    args = p.parse_args()
    dst = args.root / "final-reviews"
    dst.mkdir(exist_ok=True)
    d = pd.read_parquet(ROOT / "data/processed_50k/papers.parquet", columns=["openalex_id", "abstract"])
    corpus = SimpleNamespace(ids=d.openalex_id.tolist(), abstracts=d.abstract.tolist())
    with local_endpoint() as base:
        llm = LanguageModel(base, cache_dir=args.root / "calibrated-reviews" / "cache")
        while True:
            result = {}
            for trace in sorted(args.root.glob("*/*/*/trace.json")):
                state = json.loads(trace.read_text())
                if "answer" not in state:
                    continue
                key = trace.parent.parent.name + "/" + trace.parent.name
                dest = dst / key / "assessment.json"
                dest.parent.mkdir(exist_ok=True, parents=True)
                if not dest.is_file() or "proposals" not in json.loads(dest.read_text()):
                    grading = audit(state, corpus, llm)
                    route = navigation(state, llm)
                    save_json(
                        dest,
                        {
                            "reads": grading["reads"],
                            "claims": grading["claims"],
                            "proposals": grading["proposals"],
                            "integrity_errors": grading["integrity_errors"],
                            "route": route,
                            "issues": problems(state, grading, route),
                        },
                    )
                a = json.loads(dest.read_text())
                counts = Counter(x["relevance"] for x in a["reads"])
                result[key] = {
                    "reads": len(state["steps"]),
                    "direct": counts["direct"],
                    "bridge": counts["bridge"],
                    "off_topic": counts["off-topic"],
                    "unjustified": len(a["route"]["unjustified_reads"]),
                    "drifting_gaps": len(a["route"]["drifting_searches"]),
                    "excerpts": len(state["evidence"]),
                    "findings": len(a["claims"]),
                    "unsupported": sum(not c["supported"] for c in a["claims"]),
                    "irrelevant_claims": sum(not c["relevant"] for c in a["claims"]),
                    "integrity_errors": len(a["integrity_errors"]),
                    "issues": a["issues"],
                }
            save_json(dst / "summary.json", result)
            if len(result) >= args.expect:
                break
            time.sleep(10)


if __name__ == "__main__":
    main()
