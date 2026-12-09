"""Run a budgeted deep-dive episode and write progression artifacts."""

from __future__ import annotations

import json
from pathlib import Path

import networkx as nx
import numpy as np

from .context import ContextGraph, MasterGraph
from .policies import Policy, RandomPolicy
from .viz import draw_hk, write_progression


def pick_cross_field_seeds(master: MasterGraph, rng: np.random.Generator, k: int = 2) -> list[int]:
    """Prefer seeds from different primary fields when possible."""
    by_field: dict[str, list[int]] = {}
    for i, f in enumerate(master.fields):
        by_field.setdefault(str(f) or "unknown", []).append(i)
    fields = sorted(by_field, key=lambda f: -len(by_field[f]))
    seeds: list[int] = []
    for f in fields:
        if len(seeds) >= k:
            break
        seeds.append(int(rng.choice(by_field[f])))
    while len(seeds) < k and master.num_nodes:
        cand = int(rng.integers(0, master.num_nodes))
        if cand not in seeds:
            seeds.append(cand)
    return seeds


def resolve_seeds(master: MasterGraph, seeds: list[str] | None, rng: np.random.Generator) -> list[int]:
    if not seeds:
        return pick_cross_field_seeds(master, rng, k=2)
    id_to_idx = {oid: i for i, oid in enumerate(master.ids)}
    out: list[int] = []
    for s in seeds:
        s = s.strip()
        if s.isdigit():
            idx = int(s)
        else:
            key = s if s.startswith("W") else s
            if key not in id_to_idx:
                # try uppercase OpenAlex style
                key = key.upper() if key.upper().startswith("W") else key
            if key not in id_to_idx:
                raise KeyError(f"unknown seed {s!r}")
            idx = id_to_idx[key]
        if not (0 <= idx < master.num_nodes):
            raise ValueError(f"seed index {idx} out of range")
        out.append(idx)
    return out


def run_episode(
    master: MasterGraph,
    *,
    seeds: list[int],
    budget: int,
    out_dir: Path,
    policy: Policy | None = None,
    rng: np.random.Generator | None = None,
    layout_seed: int = 0,
) -> dict:
    """Grow H_k for `budget` reads; write step PNGs, GIF, contact sheet, history."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    policy = policy or RandomPolicy()
    rng = rng or np.random.default_rng(0)

    ctx = ContextGraph(master=master)
    ctx.init_from_seeds(seeds)

    history: list[dict] = []
    frame_paths: list[Path] = []
    positions: dict | None = None

    # Frame 0: seeds only (no pick yet).
    frame0 = out_dir / "step_00.png"
    positions = draw_hk(ctx, frame0, step=0, budget=budget, positions=positions, layout_seed=layout_seed)
    frame_paths.append(frame0)

    for step in range(1, budget + 1):
        if not ctx.frontier:
            break
        chosen = policy.pick(ctx, rng)
        info = ctx.read_and_expand(chosen)
        info["step"] = step
        history.append(info)
        frame = out_dir / f"step_{step:02d}.png"
        positions = draw_hk(ctx, frame, step=step, budget=budget, positions=positions, layout_seed=layout_seed)
        frame_paths.append(frame)

    gif_path, sheet_path = write_progression(frame_paths, out_dir)
    nx.write_graphml(ctx.graph, out_dir / "final.graphml")

    summary = {
        "budget": budget,
        "steps_run": len(history),
        "seeds": [
            {"idx": s, "id": str(master.ids[s]), "title": str(master.titles[s]), "field": str(master.fields[s])}
            for s in seeds
        ],
        "final": {
            "n_read": len(ctx.read),
            "n_frontier": len(ctx.frontier),
            "n_nodes": ctx.graph.number_of_nodes(),
            "n_edges": ctx.graph.number_of_edges(),
        },
        "history": history,
        "artifacts": {
            "frames": [str(p.name) for p in frame_paths],
            "gif": gif_path.name,
            "progression": sheet_path.name,
            "graphml": "final.graphml",
        },
    }
    (out_dir / "history.json").write_text(json.dumps(summary, indent=2))
    return summary
