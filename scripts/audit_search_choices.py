"""Compare policies on the same recorded graph state and check greedy action replay."""

import json
import sys
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.research.retrieval import Shortlist
from src.research.search_selector import SearchCorpus, from_bundle, load_search_encoder
from src.research.session import save_json

OUT = ROOT / "agent_outputs/scaled-selector-20261209"


def states(trace, corpus, idx):
    previous = set()
    query = trace["query"]
    for i, step in enumerate(trace["steps"]):
        offered = step["shortlist"]
        nodes = [idx[p["id"]] for p in offered]
        ranks = {}
        for p, n in zip(offered, nodes, strict=True):
            for route, rank in p["ranks"].items():
                if rank is not None:
                    ranks.setdefault(route, {})[n] = rank
        shortlist = Shortlist(nodes, ranks, {n: p["score"] for n, p in zip(nodes, offered, strict=True)})
        x = corpus.features(
            query, step["gap"], shortlist, previous, (trace["read_budget"] - i) / trace["read_budget"]
        )
        yield x, nodes.index(idx[step["picked"]])
        previous.add(idx[step["picked"]])


@torch.inference_mode()
def main():
    torch.set_num_threads(3)
    stage = json.loads((OUT / "graph-selection.json").read_text())["selected"]
    arms = [("prior", 0)] + [(p, s) for p in ("supervised", stage) for s in range(3)]
    policies = {
        (p, s): from_bundle(torch.load(OUT / "checkpoints" / f"{p}-s{s}.pt", weights_only=True))
        for p, s in arms
    }
    papers = pd.read_parquet(ROOT / "data/processed_50k/papers.parquet", columns=["openalex_id", "title"])
    idx = {pid: i for i, pid in enumerate(papers.openalex_id)}
    corpus = SearchCorpus(
        SimpleNamespace(titles=papers.title.to_list()),
        load_search_encoder(Path.home() / ".cache/graph-research-agent/title-reranker"),
    )
    counts = Counter()
    nontrivial = Counter()
    sizes = Counter()
    for f in sorted((OUT / "test/ranked-s0").glob("*/trace.json")):
        for x, ranked in states(json.loads(f.read_text()), corpus, idx):
            sizes[len(x)] += 1
            decisions = {k: int(v(x)[0].logits.argmax()) for k, v in policies.items()}
            assert ranked == 0
            for s in range(3):
                indicators = {
                    "decisions": 1,
                    "ppo_matches_ranked": decisions[stage, s] == ranked,
                    "ppo_matches_supervised": decisions[stage, s] == decisions["supervised", s],
                    "ppo_matches_frozen": decisions[stage, s] == decisions["prior", 0],
                }
                counts.update(indicators)
                if len(x) > 1:
                    nontrivial.update(indicators)
    replay = Counter()
    for f in sorted((OUT / "test" / f"{stage}-s0").glob("*/trace.json")):
        for x, actual in states(json.loads(f.read_text()), corpus, idx):
            replay["n"] += 1
            replay["agreed"] += int(policies[stage, 0](x)[0].logits.argmax()) == actual
    save_json(
        OUT / "matched-choices.json",
        {
            "policy_stage": stage,
            "ranked_states": sum(sizes.values()),
            "shortlist_sizes": sizes,
            "actions_on_ranked_states": counts,
            "actions_with_multiple_candidates": nontrivial,
            "greedy_replay_on_actual_ppo_states": replay,
        },
    )


if __name__ == "__main__":
    main()
