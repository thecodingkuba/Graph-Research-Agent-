"""Evaluate exploration strategies for the research agent (proposal section 4).

    python scripts/run_agent.py --data-dir data/processed_50k --gnn-runs 'runs/sage_deg_s*'
    python scripts/run_agent.py ... --mode all --max-queries 1000     # quicker, all citations

Strategies (see src/agent/explore.py), each with budgets 5/10/15/20:
    random            random inspection order
    semantic top-K    static ranking by SciBERT cosine
    static GNN        static ranking by the trained link predictor
    adaptive text     greedy agent, SciBERT scores + feedback + citation frontier
    adaptive GNN      greedy agent, link-predictor scores + feedback + citation frontier
    (--hybrid W adds static / adaptive rows for z(GNN) + W * z(text))

The adaptive strategies' beta / gamma / delta are tuned on the validation year (a grid, on a sample
of --tune-queries queries), separately for each scorer, then frozen for the test years. GNN
strategies are run once per seed run and averaged per query; paired bootstrap tests compare the
strategies on eff@b, i.e. connections recovered per inspected paper.
"""

from __future__ import annotations

import argparse
import glob
import itertools
import json
import logging
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.agent import explore as ex, scorers  # noqa: E402
from src.data import graph, splits as sp  # noqa: E402
from src.eval import metrics  # noqa: E402
from src.models.train import pick_device  # noqa: E402

log = logging.getLogger("agent")


def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data-dir", type=Path, default=ROOT / "data" / "processed_50k")
    p.add_argument("--gnn-runs", default="runs/sage_deg_s*", help="glob of trained runs (one per seed)")
    p.add_argument("--mode", choices=["cross", "all"], default="cross",
                   help="cross: inspect only other-group papers and count cross citations")
    p.add_argument("--split", choices=["val", "test"], default="test")
    p.add_argument("--budgets", type=int, nargs="+", default=[5, 10, 15, 20])
    p.add_argument("--max-queries", type=int, default=None, help="random sample of queries per year")
    p.add_argument("--hybrid", type=float, default=None, help="also run z(GNN) + W * z(text)")
    p.add_argument("--no-tune", action="store_true", help="use --beta/--gamma/--delta instead of tuning")
    p.add_argument("--beta", type=float, default=1.0)
    p.add_argument("--gamma", type=float, default=0.0)
    p.add_argument("--delta", type=float, default=1.0)
    p.add_argument("--tune-queries", type=int, default=500)
    p.add_argument("--grid-beta", type=float, nargs="+", default=[0.0, 0.5, 1.0, 2.0])
    p.add_argument("--grid-gamma", type=float, nargs="+", default=[0.0, 0.25])
    p.add_argument("--grid-delta", type=float, nargs="+", default=[0.0, 0.5, 1.0, 2.0])
    p.add_argument("--n-boot", type=int, default=10_000)
    p.add_argument("--device", default=None)
    p.add_argument("--out", type=Path, default=None, help="write results as JSON")
    return p.parse_args()


def tune(tasks, makes, data, labels, args, device) -> tuple[ex.AgentConfig, list]:
    """Grid search on validation queries; objective = mean eff@b averaged over the budgets."""
    grid, best, best_cfg = [], -1.0, None
    for b, g, d in itertools.product(args.grid_beta, args.grid_gamma, args.grid_delta):
        cfg = ex.AgentConfig(b, g, d)
        if not cfg.adaptive:
            continue
        per = [ex.run_split(tasks, m, data, labels, cfg, args.budgets, args.mode, device=device,
                            max_queries=args.tune_queries) for m in makes]
        obj = float(np.mean([metrics.mean_over_runs(per)[f"eff@{k}"].mean() for k in args.budgets]))
        grid.append({**cfg.to_dict(), "objective": obj})
        if obj > best:
            best, best_cfg = obj, cfg
    return best_cfg, grid


def main():
    args = parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    device = pick_device(args.device)
    data, _ = graph.load_dataset(args.data_dir)
    splits = sp.load_splits(args.data_dir / "splits")
    labels = splits["labels"]
    runs = sorted(d for d in glob.glob(args.gnn_runs) if (Path(d) / "model.pt").exists())
    if not runs:
        raise SystemExit(f"no trained runs match {args.gnn_runs!r}")
    log.info("device %s, mode %s, %d GNN runs: %s", device, args.mode, len(runs), ", ".join(runs))

    text = scorers.text_scorer(data)
    gnns = [scorers.gnn_scorer(Path(r), data, labels, device) for r in runs]
    families = {"text": [text], "GNN": gnns}
    if args.hybrid is not None:
        families[f"hybrid w={args.hybrid}"] = [scorers.hybrid_scorer(g, text, args.hybrid) for g in gnns]

    configs, tuning = {}, {}
    for fam, makes in families.items():
        if args.no_tune:
            configs[fam] = ex.AgentConfig(args.beta, args.gamma, args.delta)
            continue
        t0 = time.time()
        configs[fam], tuning[fam] = tune(splits["tasks"]["val"], makes, data, labels, args, device)
        log.info("tuned %s on val in %.0fs: %s", fam, time.time() - t0, configs[fam])

    strategies = {"random": ([scorers.random_scorer(data)], ex.AgentConfig()),
                  "semantic top-K": ([text], ex.AgentConfig()),
                  "static GNN": (gnns, ex.AgentConfig())}
    if args.hybrid is not None:
        strategies[f"static hybrid"] = (families[f"hybrid w={args.hybrid}"], ex.AgentConfig())
    for fam in families:
        strategies[f"adaptive {fam}"] = (families[fam], configs[fam])

    tasks = splits["tasks"][args.split]
    per_query = {}
    for name, (makes, cfg) in strategies.items():
        t0 = time.time()
        per = [ex.run_split(tasks, m, data, labels, cfg, args.budgets, args.mode, device=device,
                            max_queries=args.max_queries) for m in makes]
        per_query[name] = (metrics.mean_over_runs(per), per)
        log.info("%s: %d queries x %d runs in %.0fs", name, len(per[0]["query"]), len(per), time.time() - t0)

    cols = [f"eff@{b}" for b in args.budgets] + [f"success@{max(args.budgets)}"]
    print(f"\n{args.split.upper()} ({', '.join(str(t.year) for t in tasks)}), mode = {args.mode}, "
          f"{len(next(iter(per_query.values()))[0]['query'])} queries. eff@b = connections found per inspected paper.")
    print(f"{'strategy':<22}{'runs':>5}" + "".join(f"{c:>13}" for c in cols))
    report = {"args": {k: str(v) for k, v in vars(args).items()}, "configs": {k: v.to_dict() for k, v in configs.items()},
              "tuning": tuning, "strategies": {}}
    for name, (mean, per) in per_query.items():
        row = f"{name:<22}{len(per):>5}"
        entry = {}
        for c in cols:
            seeds = [float(p[c].mean()) for p in per]
            entry[c] = {"mean": float(mean[c].mean()), "per_run": seeds}
            row += f"{mean[c].mean():>13.4f}"
        report["strategies"][name] = entry
        print(row)

    pairs = [("adaptive GNN", "static GNN"), ("adaptive GNN", "semantic top-K"), ("adaptive GNN", "adaptive text"),
             ("static GNN", "semantic top-K"), ("adaptive text", "semantic top-K")]
    print(f"\nPaired bootstrap over queries, Δ eff@b [95% CI] (p)")
    report["paired"] = {}
    for a, b in pairs:
        row = f"{a + ' - ' + b:<34}"
        for k in args.budgets:
            t = metrics.paired_bootstrap(per_query[a][0], per_query[b][0], f"eff@{k}", n_boot=args.n_boot)
            report["paired"][f"{a} - {b} @ {k}"] = t
            row += f"  @{k}: {t['diff']:+.4f} [{t['ci'][0]:+.4f}, {t['ci'][1]:+.4f}] ({t['p']:.3f})"
        print(row)
    if args.out:
        args.out.write_text(json.dumps(report, indent=2))
        print(f"\nwrote {args.out}")


if __name__ == "__main__":
    main()
