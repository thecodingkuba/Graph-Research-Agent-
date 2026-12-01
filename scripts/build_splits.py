"""Build the temporal link-prediction splits and run sanity baselines.

    python scripts/build_splits.py                                   # data/processed -> data/processed/splits
    python scripts/build_splits.py --data-dir data/processed_small --num-neg 50

Writes splits.pt, splits_info.json and positives.parquet to <data-dir>/splits, validates them,
prints per-year statistics, then evaluates random / popularity / SciBERT-cosine on val and test.
See src/data/splits.py for the task definition.
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data import graph, splits as sp  # noqa: E402
from src.eval import baselines, metrics  # noqa: E402


def years(s: str) -> list[int]:
    """'2016-2021' or '2023,2024' -> list of ints."""
    if "-" in s:
        a, b = map(int, s.split("-"))
        return list(range(a, b + 1))
    return [int(y) for y in s.split(",")]


def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data-dir", type=Path, default=ROOT / "data" / "processed")
    p.add_argument("--out-dir", type=Path, default=None, help="default: <data-dir>/splits")
    p.add_argument("--train-years", type=years, default=None, help="default: first year + 1 .. 2021")
    p.add_argument("--val-years", type=years, default=[2022])
    p.add_argument("--test-years", type=years, default=[2023, 2024])
    p.add_argument("--num-neg", type=int, default=100, help="fixed negatives per query")
    p.add_argument("--neg-cross-frac", type=float, default=0.5, help="share of negatives from the other label")
    p.add_argument("--cross-label", choices=sp.CROSS_LABELS, default="group")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--skip-baselines", action="store_true")
    return p.parse_args()


def main():
    args = parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    log = logging.getLogger("build_splits")
    out_dir = args.out_dir or args.data_dir / "splits"

    data, papers = graph.load_dataset(args.data_dir)
    yrs = sp.default_years(data)
    yrs.update({k: v for k, v in [("train", args.train_years), ("val", args.val_years),
                                  ("test", args.test_years)] if v is not None})
    splits = sp.make_splits(data, papers, yrs, args.num_neg, args.neg_cross_frac, args.cross_label, args.seed)
    passed = sp.validate_splits(data, splits)
    log.info("All %d split checks passed", len(passed))
    sp.save_splits(out_dir, splits, papers)
    splits = sp.load_splits(out_dir)  # evaluate what downstream code will load

    cols = ["year", "snapshot_nodes", "snapshot_edges", "queries", "positives", "cross_positives",
            "queries_with_cross_positive", "excluded_refs_same_year", "excluded_refs_newer"]
    print(f"\nSplits ({args.cross_label} = cross label) -> {out_dir}")
    print(f"{'split':<6}" + "".join(f"{c.replace('_', ' ')[:14]:>15}" for c in cols))
    for name, tasks in splits["tasks"].items():
        for t in tasks:
            print(f"{name:<6}" + "".join(f"{t.stats[c]:>15}" for c in cols))

    if args.skip_baselines:
        return
    methods = {"random": baselines.random_scores(data, args.seed), "popularity (in-degree)": baselines.popularity(data),
               "scibert cosine": baselines.text_cosine(data)}
    for split in ("val", "test"):
        for mode in ("full", "sampled"):
            res = {name: metrics.evaluate(splits["tasks"][split], make, data, splits["labels"], mode=mode,
                                          seed=args.seed) for name, make in methods.items()}
            print(f"\n{split.upper()} - {mode} ranking")
            print(metrics.format_results(res))


if __name__ == "__main__":
    main()
