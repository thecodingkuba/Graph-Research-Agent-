"""Train the paper selector with fresh LLM-judged episodes and validation checkpoint selection."""

import argparse
import copy
import hashlib
from dataclasses import asdict
import json
import os
from pathlib import Path
import random

from run_research import corpus_args, load_corpus
import torch
from src.research.language import LanguageModel, local_endpoint, object_schema
from src.research.policy import Decision, PaperGraphSelector, Selector, ppo_update
from src.research.embedding_policy import (
    EMBEDDING_METHODS, EmbeddingRankSelector, load_embedding_vectors,
)
from src.research.quality import protocol_digest
from src.research.reward import ScopedRewardModel
from src.research.session import run_session, save_json


def questions(path):
    items = json.loads(path.read_text())
    if not isinstance(items, list) or not items:
        raise ValueError("Provide a JSON array of question records")
    families, seen = {}, set()
    for item in items:
        q, family, split = item["query"].strip(), item["family"].strip(), item["split"]
        if not q or not family or split not in ("train", "val", "test") or q.casefold() in seen:
            raise ValueError("Invalid split, duplicate or empty question")
        if families.setdefault(family.casefold(), split) != split:
            raise ValueError(f"Question family appears in multiple splits: {family}")
        if split != "train" and not item.get("facets"):
            raise ValueError("Evaluation questions need prespecified review facets")
        for name in ("facets", "constraints"):
            entries = item.get(name, [])
            if not isinstance(entries, list) or not all(isinstance(s, str) and s.strip() for s in entries):
                raise ValueError(f"{name} must be a list of nonempty strings")
        item.update(query=q, family=family.casefold())
        seen.add(q.casefold())
    return items


def validation_coverage(llm, state, facets):
    # Proxy used only for validation. Held-out test answer grades come from humans.
    def check(obj):
        bits = obj["supported"]
        if (
            not isinstance(bits, list)
            or len(bits) != len(facets)
            or any(type(x) != int or x not in (0, 1) for x in bits)
        ):
            raise ValueError("Return one 0 or 1 per facet, in order")
        return sum(bits) / len(bits)

    return llm.call(
        "For each facet grade the brief 1 only if answered correctly with supporting evidence. "
        "Return the field supported as an ordered array of integer grades.",
        {"facets": facets, "brief": state["answer"], "evidence": llm.bank(state["evidence"])},
        check,
        schema=object_schema(
            supported={
                "type": "array",
                "minItems": len(facets),
                "maxItems": len(facets),
                "items": {"type": "integer", "enum": [0, 1]},
            }
        ),
    )


def save_pt(path, value):
    tmp = path.with_suffix(".pt.tmp")
    torch.save(value, tmp)
    tmp.replace(path)


def publish(out, checkpoint):
    save_pt(out / "best.pt", checkpoint["best"])
    save_pt(out / "last.pt", checkpoint["last"])
    save_json(out / "history.json", checkpoint["history"])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("questions", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--updates", type=int, default=50)
    p.add_argument("--episodes", type=int, default=32)
    p.add_argument("--reads", type=int, default=20)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument(
        "--reward-protocol",
        choices=("gain-v1", "scoped-v2"),
        default=os.getenv("RESEARCH_REWARD_PROTOCOL", "gain-v1"),
    )
    p.add_argument("--resume", action="store_true", help="continue an identical run from its saved state")
    p.add_argument("--through-update", type=int, help="yield after this update for round-robin scheduling")
    p.add_argument("--collect-first", type=int, help="save this many first-update episodes before yielding")
    p.add_argument("--paper-graph", action="store_true", help="learn from title/abstract and graph vectors")
    p.add_argument(
        "--advice-embedding", choices=EMBEDDING_METHODS,
        help="replace the PPO embedding-rank feature with this Part One embedding ranking",
    )
    p.add_argument(
        "--embedding-vectors", type=Path,
        default=Path(__file__).resolve().parents[1] / "runs/embedding-context-vectors",
        help="aligned vector tables created by scripts/prepare_context_vectors.py",
    )
    corpus_args(p)
    args = p.parse_args()
    if args.paper_graph and args.advice_embedding:
        p.error("--paper-graph and --advice-embedding are separate selector ablations")
    if min(args.episodes, args.updates, args.reads) < 1:
        p.error("updates, episodes and reads must be positive")
    records = questions(args.questions)
    train = [q for q in records if q["split"] == "train"]
    val = [q for q in records if q["split"] == "val"]
    if not train or not val:
        p.error("Training requires disjoint train and val families")
    torch.set_num_threads(4)
    torch.manual_seed(args.seed)
    rng = random.Random(args.seed)
    corpus = load_corpus(args, "gnn")
    embedding_manifest_sha = None
    if args.advice_embedding:
        vectors, embedding_manifest_sha = load_embedding_vectors(
            corpus, args.embedding_vectors, args.advice_embedding
        )
        selector = EmbeddingRankSelector(args.advice_embedding, vectors, embedding_manifest_sha)
    else:
        selector = PaperGraphSelector(corpus.graph.shape[1]) if args.paper_graph else Selector()
    optimizer = torch.optim.Adam(selector.parameters(), lr=3e-4)
    cap = args.updates if args.through_update is None else args.through_update
    if not 1 <= cap <= args.updates:
        p.error("--through-update must fall within the configured update budget")
    args.out.mkdir(parents=True, exist_ok=args.resume)
    config = {
        k: str(v) if isinstance(v, Path) else v
        for k, v in vars(args).items()
        if k not in ("resume", "through_update", "collect_first")
    }
    if not args.paper_graph:
        config.pop("paper_graph")
    if args.advice_embedding is None:
        config.pop("advice_embedding")
        config.pop("embedding_vectors")
    else:
        config["embedding_manifest_sha256"] = embedding_manifest_sha
    if args.reward_protocol == "gain-v1":
        config.pop("reward_protocol")
    else:
        reward_source = Path(__file__).resolve().parents[1] / "src/research/reward.py"
        config["reward_sha256"] = hashlib.sha256(reward_source.read_bytes()).hexdigest()
    protocol = os.getenv("RESEARCH_RETRIEVAL", "dense-v1")
    if protocol != "dense-v1":
        config["retrieval_protocol"] = protocol
        config["protocol_sha256"] = protocol_digest()
    config["questions_sha256"] = hashlib.sha256(args.questions.read_bytes()).hexdigest()
    config_path = args.out / "config.json"
    if config_path.is_file() and json.loads(config_path.read_text()) != config:
        p.error("The saved training configuration or question manifest differs")
    save_json(config_path, config)
    state_path = args.out / "trainer.pt"
    best_bundle, history = None, []
    if state_path.is_file():
        saved = torch.load(state_path, map_location="cpu", weights_only=True)
        selector.load_state_dict(saved["last"]["model"])
        optimizer.load_state_dict(saved["optimizer"])
        torch.set_rng_state(saved["torch_rng"])
        rng.setstate(saved["question_rng"])
        best_bundle, history = saved["best"], saved["history"]
        publish(args.out, saved)
    if len(history) >= cap:
        return
    with local_endpoint() as base:
        model_class = ScopedRewardModel if args.reward_protocol == "scoped-v2" else LanguageModel
        llm = model_class(base, cache_dir=args.out / "llm-cache")
        for update in range(len(history) + 1, cap + 1):
            episodes = []
            for i in range(args.episodes):
                if update == 1 and args.collect_first is not None and i >= args.collect_first:
                    return
                dst = args.out / f"update-{update}/train-{i}"
                dst.mkdir(parents=True, exist_ok=True)
                query = rng.choice(train)["query"]
                experience = dst / "experience.pt"
                if experience.is_file():
                    batch = torch.load(experience, map_location="cpu", weights_only=True)
                    if batch["query"] != query:
                        raise ValueError("Checkpointed rollout belongs to another question")
                    torch.set_rng_state(batch["torch_rng"])
                    episodes.append([Decision(**entry) for entry in batch["decisions"]])
                    continue
                _, trajectory = run_session(
                    corpus,
                    llm,
                    query,
                    "gnn",
                    args.reads,
                    policy=selector,
                    train=True,
                    seed=args.seed,
                    output=dst,
                )
                save_pt(
                    experience,
                    {
                        "query": query,
                        "torch_rng": torch.get_rng_state(),
                        "decisions": [asdict(d) for d in trajectory],
                    },
                )
                episodes.append(trajectory)
            stats = ppo_update(selector, optimizer, episodes)
            rewards = [d.reward for episode in episodes for d in episode]
            stats["reward_counts"] = {str(i): rewards.count(i) for i in (0, 1, 2)}
            stats["episodes"] = len(episodes)
            by_family = {}
            for i, item in enumerate(val):
                dst = args.out / f"update-{update}/val-{i}"
                dst.mkdir(exist_ok=True)
                score_path = dst / "coverage.json"
                if score_path.is_file():
                    by_family.setdefault(item["family"], []).append(json.loads(score_path.read_text()))
                    continue
                state, _ = run_session(
                    corpus,
                    llm,
                    item["query"],
                    "gnn",
                    args.reads,
                    policy=selector,
                    fixed_budget=True,
                    seed=args.seed,
                    output=dst,
                )
                coverage = validation_coverage(llm, state, item["facets"])
                save_json(score_path, coverage)
                by_family.setdefault(item["family"], []).append(coverage)
            score = sum(sum(v) / len(v) for v in by_family.values()) / len(by_family)
            stats.update(update=update, validation_coverage=score)
            history.append(stats)
            bundle = {
                "schema": selector.schema if args.paper_graph or args.advice_embedding else "paper-selector-v1",
                **({"graph_dim": selector.graph_dim} if args.paper_graph else {}),
                **({"advice_embedding": args.advice_embedding,
                    "embedding_manifest_sha256": embedding_manifest_sha} if args.advice_embedding else {}),
                "retrieval_protocol": protocol,
                "model": selector.state_dict(),
                "update": update,
                "validation_coverage": score,
                "seed": args.seed,
                "llm": llm.model,
                "families": sorted({i["family"] for i in train + val}),
                "training_queries": [i["query"] for i in train + val],
            }
            if args.reward_protocol != "gain-v1":
                bundle.update(reward_protocol=args.reward_protocol, reward_sha256=config["reward_sha256"])
            if best_bundle is None or score > best_bundle["validation_coverage"]:
                best_bundle = copy.deepcopy(bundle)
            saved = {
                "last": bundle,
                "best": best_bundle,
                "history": history,
                "optimizer": optimizer.state_dict(),
                "torch_rng": torch.get_rng_state(),
                "question_rng": rng.getstate(),
            }
            if protocol != "dense-v1":
                save_pt(args.out / f"update-{update}" / "selector.pt", bundle)
            save_pt(state_path, saved)
            publish(args.out, saved)
            for experience in (args.out / f"update-{update}").glob("train-*/experience.pt"):
                experience.unlink()
            print(json.dumps(stats), flush=True)


if __name__ == "__main__":
    main()
