"""Run the v0 random deep-dive agent and write image progressions.

    python scripts/run_agent.py
    python scripts/run_agent.py --data-dir data/processed_viz --budget 10 --seed 0
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.agent.context import snapshot_master  # noqa: E402
from src.agent.episode import resolve_seeds, run_episode  # noqa: E402
from src.agent.policies import RandomPolicy  # noqa: E402
from src.data.graph import load_dataset  # noqa: E402


def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data-dir", type=Path, default=ROOT / "data" / "processed_viz")
    p.add_argument("--out-dir", type=Path, default=ROOT / "outputs" / "agent_runs" / "demo")
    p.add_argument("--budget", type=int, default=10)
    p.add_argument("--year-cutoff", type=int, default=None, help="keep papers/edges with year <= cutoff")
    p.add_argument("--seeds", type=str, default=None, help="comma-separated OpenAlex IDs or node indices")
    p.add_argument("--seed", type=int, default=0, help="RNG seed for random policy / auto seeds")
    return p.parse_args()


def main():
    args = parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    log = logging.getLogger("run_agent")

    data, papers = load_dataset(args.data_dir)
    master = snapshot_master(data, papers, year_cutoff=args.year_cutoff)
    log.info("master graph: %d nodes, %d directed edges (cutoff=%s)",
             master.num_nodes, master.edge_index.shape[1], args.year_cutoff)

    rng = np.random.default_rng(args.seed)
    seed_specs = [s.strip() for s in args.seeds.split(",")] if args.seeds else None
    seeds = resolve_seeds(master, seed_specs, rng)
    log.info("seeds: %s", [(s, master.ids[s], master.short_title(s)) for s in seeds])

    summary = run_episode(
        master,
        seeds=seeds,
        budget=args.budget,
        out_dir=args.out_dir,
        policy=RandomPolicy(),
        rng=rng,
        layout_seed=args.seed,
    )
    art = summary["artifacts"]
    log.info(
        "done: %d steps · read=%d frontier=%d | %s %s %s",
        summary["steps_run"],
        summary["final"]["n_read"],
        summary["final"]["n_frontier"],
        args.out_dir / art["gif"],
        args.out_dir / art["progression"],
        args.out_dir / "history.json",
    )


if __name__ == "__main__":
    main()
