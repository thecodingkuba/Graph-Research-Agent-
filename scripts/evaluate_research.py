"""Run matched sessions and export blinded review packets; optionally grade the next-read pool."""

import argparse
import hashlib
import json
import os
from collections import defaultdict
from pathlib import Path
import random
import time

from run_research import ROOT, corpus_args, load_selector
from src.research.search_selector import corpus_for_selector, query_hash
from train_research_policy import questions
import numpy as np
import torch
from src.research.language import LanguageModel, local_endpoint
from src.research.retrieval import Corpus, CONTROLLERS, RANKERS
from src.research.quality import audit, navigation, problems, protocol_digest, reviewer_digest
from src.research.session import run_session, save_json, render


def audit_first_attempts(directory, sessions, corpus, llm):
    """Annotate frozen first attempts after all arms finish. Never launch another trajectory."""
    audit_dir = directory / "trajectory-audit"
    audit_dir.mkdir(exist_ok=True)
    fingerprint = reviewer_digest()
    summary = []
    for item in sessions:
        name = f"q{item['query_index']}-{item['arm']}"
        trace = directory / name / "trace.json"
        digest = hashlib.sha256(trace.read_bytes()).hexdigest()
        out = audit_dir / f"{name}.json"
        receipt = json.loads(out.read_text()) if out.is_file() else {}
        if (receipt.get("source_sha256"), receipt.get("reviewer_sha256")) != (digest, fingerprint):
            state = json.loads(trace.read_text())
            source = audit(state, corpus, llm)
            route = navigation(state, llm)
            receipt = {
                "source_sha256": digest,
                "reviewer_sha256": fingerprint,
                "source_audit": source,
                "navigation": route,
                "issues": problems(state, source, route),
            }
            save_json(out, receipt)
        summary.append({"trajectory": name, "reads": item["reads"], "issues": receipt["issues"]})
    save_json(audit_dir / "summary.json", summary)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("questions", type=Path)
    p.add_argument(
        "--resume",
        action="store_true",
        help="reuse finished questions and arm sessions with identical settings",
    )
    p.add_argument("--through-question", type=int, help="yield after this many test questions")
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--policy", type=Path)
    p.add_argument("--arms", nargs="+", default=["gnn", "ppo"], choices=(*CONTROLLERS, *RANKERS, "ppo"))
    p.add_argument(
        "--next-read", nargs="+", choices=RANKERS, help="score these rankers on shared text reading states"
    )
    p.add_argument("--gat-run", type=Path, default=ROOT / "runs/s8k_gat_deg")
    p.add_argument("--mlp-run", type=Path, default=ROOT / "runs/mlp_deg_s0")
    p.add_argument("--budgets", type=int, nargs="+", default=[5, 10, 15, 20])
    p.add_argument("--seed", type=int, default=0)
    p.add_argument(
        "--embedding-vectors", type=Path, default=ROOT / "runs/embedding-context-vectors",
        help="aligned vector tables for an embedding-rank PPO checkpoint",
    )
    corpus_args(p)
    args = p.parse_args()
    tests = [r for r in questions(args.questions) if r["split"] == "test"]
    if args.through_question is not None and not 1 <= args.through_question <= len(tests):
        p.error("--through-question must be between one and the number of test questions")
    if not tests or min(args.budgets) < 1 or len(set(args.arms)) != len(args.arms):
        p.error("Provide distinct arms, positive budgets and at least one test query")
    if "ppo" in args.arms and not args.policy:
        p.error("PPO requires --policy")
    policy_meta = None
    if "ppo" in args.arms:
        policy_meta = torch.load(args.policy, map_location="cpu", weights_only=True)
        used_families = {f.strip().casefold() for f in policy_meta["families"]}
        used_queries = {q.strip().casefold() for q in policy_meta["training_queries"]}
        used_hashes = set(policy_meta.get("training_query_hashes", "").splitlines())
        if policy_meta.get("schema") == "scientific-search-selector-v1":
            os.environ.setdefault("RESEARCH_RETRIEVAL", policy_meta["retrieval_protocol"])
        if any(t["family"] in used_families or t["query"].casefold() in used_queries or query_hash(t["query"]) in used_hashes for t in tests):
            p.error("Test queries or families overlap the PPO checkpoint training/validation set")
    torch.set_num_threads(4)
    corpus = Corpus(args.data_dir, cutoff=args.cutoff, walk_file=args.walk_index)
    runs = {
        "sage": args.checkpoint or ROOT / "runs/sage_deg_knn100_s0",
        "gat": args.gat_run,
        "mlp": args.mlp_run,
    }

    def activate(method):
        kind = method.split("-")[0]
        if kind in ("gnn", "ppo"):
            kind = "sage"
        if kind in runs and getattr(corpus, "kind", None) != kind:
            corpus._load_model(runs[kind])
            if corpus.kind != kind:
                raise ValueError(f"Expected a {kind} checkpoint in {runs[kind]}")

    needed = set(args.arms) | set(args.next_read or [])
    if needed.intersection({"walk", "deepwalk"}) and corpus.walk is None:
        p.error("Walk methods require --walk-index")
    # Fail early on incompatible checkpoints before generating any model calls.
    for method in sorted(needed):
        activate(method)
    policy = load_selector(args.policy, corpus, args.embedding_vectors) if policy_meta else None
    policy_corpus = corpus_for_selector(corpus, policy)
    args.out.mkdir(parents=True, exist_ok=args.resume)
    config = {
        k: str(v) if isinstance(v, Path) else v
        for k, v in vars(args).items()
        if k not in ("resume", "through_question")
    }
    if os.getenv("RESEARCH_RETRIEVAL", "dense-v1") != "dense-v1":
        config["retrieval_protocol"] = os.environ["RESEARCH_RETRIEVAL"]
        config["protocol_sha256"] = protocol_digest()
    config["questions_sha256"] = hashlib.sha256(args.questions.read_bytes()).hexdigest()
    if args.policy:
        config["policy_sha256"] = hashlib.sha256(args.policy.read_bytes()).hexdigest()
    config_path = args.out / "config.json"
    if config_path.exists() and json.loads(config_path.read_text()) != config:
        p.error("Saved evaluation inputs or policy differ")
    save_json(config_path, config)
    raw, review, key, next_packets = [], [], [], []
    with local_endpoint() as base:
        llm = LanguageModel(base, cache_dir=args.out / "llm-cache")
        for qi, question in enumerate(tests):
            if qi == args.through_question:
                return
            totals = raw, review, key, next_packets
            checkpoint = args.out / f"completed-question-{qi}.json"
            if checkpoint.is_file():
                for accumulator, values in zip(totals, json.loads(checkpoint.read_text()), strict=True):
                    accumulator.extend(values)
                continue
            starts = [len(acc) for acc in totals]
            query = question["query"]
            if args.next_read:

                def compare(step, q, gap, anchors, read, evidence):
                    pool = defaultdict(list)
                    for method in args.next_read:
                        activate(method)
                        ranked = corpus.shortlist(
                            q, gap, anchors, read, method, np.random.default_rng(args.seed + qi + step)
                        )
                        for rank, node in enumerate(ranked.nodes[:5], 1):
                            pool[node].append({"arm": method, "rank": rank})
                    nodes = sorted(pool)
                    random.Random(args.seed + qi + step).shuffle(nodes)
                    for node in nodes:
                        uid = f"next-{qi}-{step}-{node}"
                        next_packets.append(
                            {
                                "id": uid,
                                "query": q,
                                "gap": gap,
                                "prior_evidence": llm.bank(evidence),
                                "title": corpus.titles[node],
                                "abstract": corpus.abstracts[node],
                                "grade_0_1_2": None,
                            }
                        )
                        key.append(
                            {
                                "id": uid,
                                "family": question["family"],
                                "query_index": qi,
                                "step": step,
                                "nominations": pool[node],
                            }
                        )

                run_session(
                    corpus,
                    llm,
                    query,
                    "text",
                    6,
                    seed=args.seed,
                    fixed_budget=True,
                    shared_rankers=compare,
                )
            for arm in args.arms:
                activate(arm)
                dst = args.out / f"q{qi}-{arm}"
                dst.mkdir(exist_ok=True)
                receipt = dst / "elapsed.json"
                if receipt.is_file():
                    state = json.loads((dst / "trace.json").read_text())
                    elapsed = json.loads(receipt.read_text())
                else:
                    start = time.monotonic()
                    state, _ = run_session(
                        policy_corpus if arm == "ppo" else corpus,
                        llm,
                        query,
                        "gnn" if arm == "ppo" else arm,
                        max(args.budgets),
                        policy=policy if arm == "ppo" else None,
                        fixed_budget=True,
                        seed=args.seed,
                        output=dst,
                        checkpoints=args.budgets,
                    )
                    elapsed = time.monotonic() - start
                    save_json(receipt, elapsed)
                raw.append(
                    {
                        "family": question["family"],
                        "arm": arm,
                        "query_index": qi,
                        "reads": len(state["steps"]),
                        "seconds": elapsed,
                        "tokens": state["tokens"],
                        "stop": state["stop_reason"],
                    }
                )
                for budget in args.budgets:
                    actual = min(budget, len(state["steps"]))
                    evidence_ids = {e for event in state["steps"][:actual] for e in event["evidence_ids"]}
                    bank = [e for e in state["evidence"] if e["evidence_id"] in evidence_ids]
                    answer = state["briefs"].get(str(budget), state["answer"])
                    review.append(
                        (
                            {
                                "query": query,
                                "facets": question["facets"],
                                "brief": render(query, answer, bank),
                                "grades": [None] * len(question["facets"]),
                                "claim_review": [
                                    {
                                        "claim": finding["text"],
                                        "cited_evidence": finding["refs"],
                                        "supported": None,
                                    }
                                    for finding in answer["findings"]
                                ],
                                "constraint_review": [
                                    {"constraint": constraint, "violated": None}
                                    for constraint in question.get("constraints", [])
                                ],
                            },
                            {
                                "family": question["family"],
                                "query_index": qi,
                                "arm": arm,
                                "budget": budget,
                                "actual_reads": actual,
                            },
                        )
                    )
            save_json(checkpoint, [acc[n:] for acc, n in zip(totals, starts)])
        if corpus.protocol == "grounded-v7":
            audit_first_attempts(args.out, raw, corpus, llm)
    random.Random(args.seed).shuffle(review)
    packets = []
    for i, (record, hidden) in enumerate(review):
        uid = f"brief-{i:05d}"
        packets.append({"id": uid, **record})
        key.append({"id": uid, **hidden})
    save_json(args.out / "review.json", packets)
    save_json(args.out / "next-read-review.json", next_packets)
    save_json(args.out / "review-key.json", key)
    save_json(args.out / "usage.json", raw)
    print(f"{len(packets)} blinded briefs and {len(next_packets)} pooled next-read items in {args.out}")


if __name__ == "__main__":
    main()
