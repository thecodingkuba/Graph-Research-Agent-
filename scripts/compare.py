"""Compare trained models across seeds, with paired bootstrap tests over queries.

    python scripts/compare.py mlp='runs/mlp_s*' sage='runs/sage_s*' sage_deg='runs/sage_deg_s*' \
        --reference mlp --baselines

Each positional argument is NAME=GLOB. The runs matching a glob are seeds of one model. For each
model the script prints, per subset (all / cross):
  - the mean and standard deviation over seeds of the split-level metric, and
  - a paired bootstrap of (model - reference) on per-query metrics averaged over seeds.
    Because queries are matched, this is the right test for "is A better than B", not
    overlapping confidence intervals.

--baselines adds in-degree and SciBERT cosine (deterministic, so one "seed"), evaluated on the same
split. Results are also written as JSON with --out.
"""

from __future__ import annotations

import argparse
import glob
import json
import sys
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.eval import metrics  # noqa: E402


def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("groups", nargs="+", help="NAME=GLOB, e.g. sage='runs/sage_s*'")
    p.add_argument("--reference", default=None, help="group to compare against (default: the first)")
    p.add_argument("--split", default="test", choices=["val", "test"])
    p.add_argument("--metrics", nargs="+", default=["mrr", "r@50"])
    p.add_argument("--baselines", action="store_true", help="also evaluate in-degree and SciBERT cosine")
    p.add_argument("--data-dir", type=Path, default=None,
                   help="dataset for --baselines (default: the reference run's data_dir)")
    p.add_argument("--n-boot", type=int, default=10_000)
    p.add_argument("--out", type=Path, default=None, help="write the comparison as JSON")
    return p.parse_args()


def load_group(pattern: str, split: str) -> tuple[list[dict], list[dict], dict]:
    dirs = sorted(d for d in glob.glob(pattern) if (Path(d) / "per_query.pt").exists())
    if not dirs:
        raise SystemExit(f"no finished runs (with per_query.pt) match {pattern!r}")
    pq = [torch.load(Path(d) / "per_query.pt", weights_only=False)[f"{split}_full"] for d in dirs]
    res = [json.loads((Path(d) / "results.json").read_text())[f"{split}_full"] for d in dirs]
    cfg = json.loads((Path(dirs[0]) / "config.json").read_text())
    return pq, res, {"runs": dirs, "config": cfg}


def baseline_per_query(cfg: dict, split: str, data_dir: Path | None = None) -> dict[str, list[dict]]:
    from src.data import graph, splits as sp
    from src.eval import baselines
    from src.models.train import pick_device
    data_dir = data_dir or Path(cfg["data_dir"])
    data, _ = graph.load_dataset(data_dir)
    splits_dir = Path(cfg["splits_dir"]) if cfg.get("splits_dir") and cfg["splits_dir"] != "None" else data_dir / "splits"
    splits = sp.load_splits(splits_dir if splits_dir.exists() else data_dir / "splits")
    out = {}
    for name, make in {"in-degree": baselines.popularity(data), "scibert cosine": baselines.text_cosine(data)}.items():
        r = metrics.evaluate(splits["tasks"][split], make, data, splits["labels"], mode="full", per_query=True,
                             device=pick_device(None))
        out[name] = ([r["per_query"]], [{s: r[s] for s in ("all", "cross") if s in r}])
    return out


def main():
    args = parse_args()
    groups = {}
    for g in args.groups:
        name, _, pattern = g.partition("=")
        if not pattern:
            raise SystemExit(f"expected NAME=GLOB, got {g!r}")
        pq, res, meta = load_group(pattern, args.split)
        groups[name] = (pq, res, meta)
    ref = args.reference or next(iter(groups))
    if ref not in groups:
        raise SystemExit(f"reference {ref!r} is not one of {list(groups)}")
    if args.baselines:
        for name, (pq, res) in baseline_per_query(groups[ref][2]["config"], args.split, args.data_dir).items():
            groups[name] = (pq, res, {"runs": [], "config": {}})

    report = {"split": args.split, "reference": ref, "groups": {}}
    ref_pq = groups[ref][0]
    for subset in ("all", "cross"):
        print(f"\n{args.split.upper()} full ranking, subset = {subset}   (paired vs {ref}, mean over seeds)")
        head = f"{'model':<18}{'seeds':>6}" + "".join(f"{m:>23}" for m in args.metrics) + \
            "".join(f"{'Δ' + m + ' vs ref [95% CI]':>31}{'p':>8}" for m in args.metrics)
        print(head)
        for name, (pq, res, meta) in groups.items():
            row = f"{name:<18}{len(pq):>6}"
            entry = report["groups"].setdefault(name, {"runs": meta["runs"]}).setdefault(subset, {})
            for m in args.metrics:
                vals = np.array([r[subset][m] for r in res if subset in r])
                sd = vals.std(ddof=1) if len(vals) > 1 else 0.0
                entry[m] = {"mean": float(vals.mean()), "sd": float(sd), "per_seed": vals.tolist()}
                row += f"{vals.mean():>14.4f} ± {sd:.4f}"
            for m in args.metrics:
                if name == ref:
                    row += f"{'(reference)':>31}{'':>8}"
                    continue
                a = metrics.mean_over_runs([p[subset] for p in pq])
                b = metrics.mean_over_runs([p[subset] for p in ref_pq])
                t = metrics.paired_bootstrap(a, b, m, n_boot=args.n_boot)
                entry[f"paired_{m}"] = t
                row += f"{t['diff']:>+12.4f} [{t['ci'][0]:+.4f}, {t['ci'][1]:+.4f}]{t['p']:>8.4f}"
            print(row)
    if args.out:
        args.out.write_text(json.dumps(report, indent=2))
        print(f"\nwrote {args.out}")


if __name__ == "__main__":
    main()
