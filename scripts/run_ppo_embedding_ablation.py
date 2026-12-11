"""Train and evaluate matched PPO policies with different Part One embedding ranks."""
from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import json
import os
from pathlib import Path
import random
import statistics
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from train_research_policy import questions
from src.research.answerability import load_answerability
from src.research.embedding_policy import (
    EMBEDDING_METHODS,
    EmbeddingRankSelector,
    load_embedding_vectors,
)
from src.research.language import LanguageModel, local_endpoint, object_schema
from src.research.quality import protocol_digest
from src.research.retrieval import Corpus
from src.research.session import run_session, save_json
from src.research.trajectory_assessment import assess
import torch

DEFAULT_METHODS = ("scibert", "mlp", "sage", "gat", "deepwalk", "joint")
DEFAULT_QUESTIONS = ROOT / "data_examples/research_overnight_20261209.json"
DEFAULT_OUT = ROOT / "runs/ppo-embedding-ablation"
DEFAULT_VECTORS = ROOT / "runs/embedding-context-vectors"


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def grade_facets(llm, question, answer, evidence):
    facets = question["facets"]
    if not answer["findings"]:
        return [0] * len(facets)
    source_ids = {i for finding in answer["findings"] for i in finding["refs"]}

    def validate(obj):
        bits = obj["supported"]
        if len(bits) != len(facets) or any(type(bit) != int or bit not in (0, 1) for bit in bits):
            raise ValueError("Invalid facet grades")
        return bits

    return llm.call(
        "Grade each original question facet in order. Give 1 only if a released finding correctly "
        "addresses the facet and its cited excerpt supplies that detail. Give 0 for unanswered, "
        "adjacent, or unsupported facets.",
        {
            "question": question["query"],
            "facets": facets,
            "findings": answer["findings"],
            "sources": llm.bank([item for item in evidence if item["evidence_id"] in source_ids]),
        },
        validate,
        70,
        schema=object_schema(supported={
            "type": "array", "minItems": len(facets), "maxItems": len(facets),
            "items": {"type": "integer", "enum": [0, 1]},
        }),
    )


def run_training(args):
    train_script = ROOT / "scripts/train_research_policy.py"
    for method in args.methods:
        for seed in args.seeds:
            out = args.out / "checkpoints" / method / f"seed-{seed}"
            command = [
                sys.executable, str(train_script), str(args.questions), "--out", str(out),
                "--updates", str(args.updates), "--episodes", str(args.episodes),
                "--reads", str(args.reads), "--seed", str(seed),
                "--advice-embedding", method, "--embedding-vectors", str(args.embedding_vectors),
                "--data-dir", str(args.data_dir), "--checkpoint", str(args.checkpoint),
                "--resume",
            ]
            if args.cutoff is not None:
                command.extend(("--cutoff", str(args.cutoff)))
            if args.reward_protocol:
                command.extend(("--reward-protocol", args.reward_protocol))
            print(f"Training {method}, seed {seed}", flush=True)
            subprocess.run(command, cwd=ROOT, check=True)


def family_bootstrap(rows, seeds, families, value_key, *, draws=20_000, seed=20261210):
    """Hierarchical bootstrap of training seeds and held-out topic families."""
    by_pair = defaultdict(list)
    for row in rows:
        by_pair[(row["seed"], row["family"])].append(row[value_key])
    rng = random.Random(seed)
    samples = []
    for _ in range(draws):
        picked_seeds = [rng.choice(seeds) for _ in seeds]
        picked_families = [rng.choice(families) for _ in families]
        sample = [
            value
            for s in picked_seeds
            for family in picked_families
            for value in by_pair[(s, family)]
        ]
        samples.append(statistics.mean(sample))
    samples.sort()
    return [samples[int(0.025 * draws)], samples[int(0.975 * draws) - 1]]


def summarize(rows, methods, seeds):
    families = sorted({row["family"] for row in rows})
    summary = {}
    for method in methods:
        subset = [row for row in rows if row["method"] == method]
        mean10 = statistics.mean(row["supported_facets"] for row in subset)
        ci10 = [x * 10 for x in family_bootstrap(
            subset, seeds, families, "facets_per_read", seed=20261210 + EMBEDDING_METHODS.index(method)
        )]
        entry = {
            "runs": len(subset),
            "questions": len({row["question_index"] for row in subset}),
            "seeds": len({row["seed"] for row in subset}),
            "mean_distinct_facets_per_10_reads": mean10,
            "mean_facets_per_read": mean10 / 10,
            "ci95_facets_per_10_reads": ci10,
            "pass_rate": statistics.mean(row["passed"] for row in subset),
        }
        if "sage" in methods and method != "sage":
            reference = [row for row in rows if row["method"] == "sage"]
            by_key = {(r["seed"], r["question_index"]): r for r in reference}
            paired = [
                {**row, "delta_per_read": row["facets_per_read"] - by_key[(row["seed"], row["question_index"])]["facets_per_read"]}
                for row in subset
            ]
            delta10 = statistics.mean(row["delta_per_read"] for row in paired) * 10
            # Bootstrap the paired delta directly, retaining each seed/question pair.
            delta_ci = [x * 10 for x in family_bootstrap(
                paired, seeds, families, "delta_per_read", seed=20261220 + EMBEDDING_METHODS.index(method)
            )]
            entry["delta_vs_sage_per_10_reads"] = delta10
            entry["delta_vs_sage_ci95"] = delta_ci
        summary[method] = entry
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--questions", type=Path, default=DEFAULT_QUESTIONS)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--embedding-vectors", type=Path, default=DEFAULT_VECTORS)
    parser.add_argument("--methods", nargs="+", choices=EMBEDDING_METHODS, default=list(DEFAULT_METHODS))
    parser.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2])
    parser.add_argument("--updates", type=int, default=50)
    parser.add_argument("--episodes", type=int, default=32)
    parser.add_argument("--reads", type=int, default=10)
    parser.add_argument("--reward-protocol", choices=("gain-v1", "scoped-v2"))
    parser.add_argument("--skip-training", action="store_true", help="evaluate existing best.pt checkpoints")
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data/processed_50k")
    parser.add_argument("--checkpoint", type=Path, default=ROOT / "runs/sage_deg_knn100_s0")
    parser.add_argument("--cutoff", type=int)
    args = parser.parse_args()
    if len(set(args.methods)) != len(args.methods) or len(set(args.seeds)) != len(args.seeds):
        parser.error("Methods and seeds must be unique")
    if min(args.reads, args.updates, args.episodes) < 1:
        parser.error("Reads, updates and episodes must be positive")
    if "sage" not in args.methods:
        parser.error("Include sage as the paired reference method")

    os.environ["RESEARCH_RETRIEVAL"] = "grounded-v7"
    torch.set_num_threads(4)
    args.out.mkdir(parents=True, exist_ok=True)
    if not args.skip_training:
        run_training(args)

    tests = [item for item in questions(args.questions) if item["split"] == "test"]
    if not tests:
        parser.error("The question manifest has no held-out test questions")
    corpus = Corpus(args.data_dir, checkpoint=args.checkpoint, cutoff=args.cutoff)
    extractor = load_answerability(Path.home() / ".cache/graph-research-agent/answerability")
    vector_info = {}
    vector_cache = {}
    manifest_sha = None
    for space in ("scibert", "mlp", "sage", "gat", "deepwalk"):
        table_set, manifest_sha = load_embedding_vectors(
            corpus, args.embedding_vectors, space
        )
        vector_cache[space] = table_set[space]
    for method in args.methods:
        vector_info[method] = manifest_sha

    config = {
        "methods": args.methods,
        "seeds": args.seeds,
        "reads": args.reads,
        "updates": args.updates,
        "episodes_per_update": args.episodes,
        "question_manifest_sha256": sha(args.questions),
        "embedding_manifest_sha256": vector_info,
        "retrieval_protocol": "grounded-v7",
        "protocol_sha256": protocol_digest(),
        "candidate_generator": "fixed grounded-v7 fused text + GraphSAGE top-50",
        "llm_screen": "shared direct-title screen, up to four candidates",
        "primary_metric": "distinct supported question facets accumulated in first 10 reads",
        "reward_protocol": args.reward_protocol or os.getenv("RESEARCH_REWARD_PROTOCOL", "gain-v1"),
    }
    config_path = args.out / "config.json"
    if config_path.is_file() and json.loads(config_path.read_text()) != config:
        raise ValueError(f"Experiment configuration differs from saved {config_path}")
    save_json(config_path, config)
    records = []
    with local_endpoint() as base:
        llm = LanguageModel(base, cache_dir=args.out / "llm-cache")
        for method in args.methods:
            vectors = vector_cache if method == "joint" else vector_cache[method]
            for seed in args.seeds:
                checkpoint = args.out / "checkpoints" / method / f"seed-{seed}" / "best.pt"
                if not checkpoint.is_file():
                    raise FileNotFoundError(checkpoint)
                bundle = torch.load(checkpoint, map_location="cpu", weights_only=True)
                if bundle.get("schema") != EmbeddingRankSelector.schema:
                    raise ValueError(f"Wrong checkpoint schema: {checkpoint}")
                if bundle.get("embedding_manifest_sha256") != manifest_sha:
                    raise ValueError(f"Embedding manifest mismatch: {checkpoint}")
                selector = EmbeddingRankSelector(method, vectors, manifest_sha).eval()
                selector.load_state_dict(bundle["model"])
                for qindex, question in enumerate(tests):
                    folder = args.out / "test" / method / f"seed-{seed}" / f"q{qindex:02d}"
                    folder.mkdir(parents=True, exist_ok=True)
                    trace_path = folder / "trace.json"
                    assessment_path = folder / "assessment.json"
                    if assessment_path.is_file() and trace_path.is_file():
                        trace = json.loads(trace_path.read_text())
                        report = json.loads(assessment_path.read_text())
                    else:
                        if trace_path.is_file():
                            trace = json.loads(trace_path.read_text())
                        else:
                            trace, _ = run_session(
                                corpus, llm, question["query"], "gnn", args.reads,
                                policy=selector, fixed_budget=True, seed=seed, output=folder,
                            )
                            save_json(trace_path, trace)
                        report = assess(trace, corpus, llm, extractor)
                        report["facet_grades"] = grade_facets(
                            llm, question, report["released_answer"], trace["evidence"]
                        )
                        report["actual_reads"] = len(trace["steps"])
                        save_json(assessment_path, report)
                    if report.get("actual_reads") != args.reads:
                        raise ValueError(f"Unexpected read count in {assessment_path}")
                    records.append({
                        "method": method,
                        "seed": seed,
                        "question_index": qindex,
                        "family": question["family"],
                        "supported_facets": sum(report["facet_grades"]),
                        "facets_per_read": sum(report["facet_grades"]) / args.reads,
                        "passed": int(report["passed"]),
                        "reads": report["actual_reads"],
                    })
                    save_json(args.out / "runs.json", records)
                    print(method, seed, qindex, sum(report["facet_grades"]), flush=True)
        llm.session.close()

    summary = summarize(records, args.methods, args.seeds)
    save_json(args.out / "summary.json", {"config": config, "metrics": summary, "runs": records})
    lines = [
        "# PPO embedding-rank ablation",
        "",
        "Each PPO policy receives the same 776-dimensional state. The embedding-route rank feature is replaced by the selected Part One embedding method's rank over the common retrieved candidate pool. Each method is trained separately with the same PPO protocol.",
        "",
        f"Held-out evaluation: {len(tests)} questions across {len({q['family'] for q in tests})} topic families; {len(args.seeds)} training seeds; {args.reads} reads per question.",
        "",
        "| PPO rank input | Distinct supported facets per 10 reads (95% CI) | Per-read rate | Answer pass rate | Delta vs GraphSAGE (95% CI) |",
        "|---|---:|---:|---:|---:|",
    ]
    for method in args.methods:
        entry = summary[method]
        low, high = entry["ci95_facets_per_10_reads"]
        delta = entry.get("delta_vs_sage_per_10_reads")
        delta_ci = entry.get("delta_vs_sage_ci95")
        delta_text = "reference" if delta is None else f"{delta:+.2f} [{delta_ci[0]:+.2f}, {delta_ci[1]:+.2f}]"
        lines.append(
            f"| {method} | {entry['mean_distinct_facets_per_10_reads']:.2f} "
            f"[{low:.2f}, {high:.2f}] | {entry['mean_facets_per_read']:.3f} | "
            f"{entry['pass_rate']:.1%} | {delta_text} |"
        )
    lines.extend([
        "",
        "Facet grades are 1 only when a released finding answers a prespecified question facet and its cited excerpt supports that detail; otherwise they are 0. Confidence intervals resample training seeds and topic families. They describe automated pilot grades, not independent human adjudication.",
        "",
    ])
    (args.out / "RESULTS.md").write_text("\n".join(lines))
    print(f"Wrote {args.out / 'RESULTS.md'}", flush=True)


if __name__ == "__main__":
    main()
