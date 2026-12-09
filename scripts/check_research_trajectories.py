"""Replay the same development questions and score decisions blind to retrieval and policy."""

import argparse
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path

import torch
from run_research import ROOT, load_selector
from src.research.search_selector import corpus_for_selector
from src.research.language import LanguageModel, local_endpoint
from src.research.retrieval import Corpus
from src.research.session import run_session, save_json

FAMILIES = ("replay-retention", "forecast-intervals", "stain-normalization")
READS = 4


from src.research.quality import audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--selector", type=Path, default=ROOT / "runs/research_ppo_local/best.pt")
    parser.add_argument("--protocols", nargs="+", default=["dense-v1", "hybrid-v2"])
    parser.add_argument("--families", nargs="+", default=list(FAMILIES))
    parser.add_argument(
        "--separate-questions", type=Path, default=ROOT / "data_examples/research_overnight_20261209.json"
    )
    args = parser.parse_args()
    torch.set_num_threads(2)
    manifest = json.loads(args.separate_questions.read_text())
    questions = [
        next(q["query"] for q in manifest if q["family"] == family and q["split"] in ("train", "val"))
        for family in args.families
    ]
    args.out.mkdir(parents=True, exist_ok=True)
    policy = load_selector(args.selector)
    checkpoint_hash = sha256(args.selector.read_bytes()).hexdigest()
    results = {}
    with local_endpoint() as base:
        model = LanguageModel(base, cache_dir=args.cache or args.out / "responses")
        for protocol in args.protocols:
            os.environ["RESEARCH_RETRIEVAL"] = protocol
            corpus = Corpus(ROOT / "data/processed_50k", checkpoint=ROOT / "runs/sage_deg_knn100_s0")
            corpus = corpus_for_selector(corpus, policy)
            for family, q in zip(args.families, questions):
                for arm in ("ranked", "ppo"):
                    dst = args.out / protocol / (family + "-" + arm)
                    dst.mkdir(parents=True, exist_ok=True)
                    config = {
                        "question": q,
                        "arm": arm,
                        "protocol": protocol,
                        "reads": READS,
                        "selector_sha256": checkpoint_hash if arm == "ppo" else None,
                        "seed": 0,
                    }
                    if (dst / "config.json").exists() and json.loads(
                        (dst / "config.json").read_text()
                    ) != config:
                        raise ValueError(f"Mismatched audit inputs at {dst}")
                    save_json(dst / "config.json", config)
                    tr = dst / "trace.json"
                    state = json.loads(tr.read_text()) if tr.exists() else {}
                    if not state.get("answer"):
                        state, _ = run_session(
                            corpus,
                            model,
                            q,
                            "gnn",
                            READS,
                            policy=policy if arm == "ppo" else None,
                            seed=0,
                            fixed_budget=True,
                            output=dst,
                        )
                    ap = dst / "audit.json"
                    if not ap.is_file():
                        save_json(ap, audit(state, corpus, model))
                    report = json.loads(ap.read_text())
                    counts = Counter(x["relevance"] for x in report["reads"])
                    results[f"{protocol}/{family}-{arm}"] = {
                        "reads": len(state["steps"]),
                        "direct": counts["direct"],
                        "bridge": counts["bridge"],
                        "off_topic": counts["off-topic"],
                        "excerpts": len(state["evidence"]),
                        "claims": len(report["claims"]),
                        "unsupported": sum(not c["supported"] for c in report["claims"]),
                        "irrelevant_claims": sum(not c["relevant"] for c in report["claims"]),
                        "integrity_errors": len(report["integrity_errors"]),
                    }
                    save_json(args.out / "comparison.json", results)
                    print(protocol, family, arm, dict(counts), flush=True)
            del corpus
    save_json(
        args.out / "completed.json",
        {"results": results, "questions": questions, "selector_sha256": checkpoint_hash},
    )


if __name__ == "__main__":
    main()
