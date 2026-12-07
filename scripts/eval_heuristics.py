"""Evaluate the classic graph heuristics (src/eval/baselines.py) like a trained model.

    python scripts/eval_heuristics.py --data-dir data/processed_50k
    python scripts/compare.py sage_deg='runs/sage_deg_s*' cn='runs/heur_common_neighbors' \
        aa='runs/heur_adamic-adar' ppr='runs/heur_personalized_pagerank' pr='runs/heur_pagerank' \
        --reference sage_deg

For heuristics that use a text-kNN pseudo-neighborhood (common neighbors, Adamic-Adar,
personalized PageRank), k is chosen on the validation year only, by the mean of full-ranking MRR on
all links and on cross links. Each heuristic is then written to runs/heur_<name>/ with the same
files as a training run (config.json, results.json, per_query.pt), so scripts/compare.py can
compare it with the GNNs in paired tests.
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
import time
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data import graph, splits as sp  # noqa: E402
from src.eval import baselines as bl, metrics  # noqa: E402
from src.models.train import pick_device  # noqa: E402

log = logging.getLogger("heuristics")


def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data-dir", type=Path, default=ROOT / "data" / "processed_50k")
    p.add_argument("--heuristics", nargs="+", default=list(bl.HEURISTICS))
    p.add_argument("--ks", type=int, nargs="+", default=[5, 10, 20, 50, 100, 200])
    p.add_argument("--prefix", default="heur_", help="run directory prefix under runs/")
    p.add_argument("--device", default=None, help="device for ranking (the heuristics run on the CPU)")
    return p.parse_args()


def main():
    args = parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    device = pick_device(args.device)
    data, _ = graph.load_dataset(args.data_dir)
    splits = sp.load_splits(args.data_dir / "splits")
    labels, tasks = splits["labels"], splits["tasks"]

    for name in args.heuristics:
        factory = bl.HEURISTICS[name]
        uses_k = name != "pagerank"
        tuning = []
        if uses_k:
            for k in args.ks:
                t0 = time.time()
                r = metrics.evaluate(tasks["val"], factory(data, k=k), data, labels, mode="full", device=device)
                obj = (r["all"]["mrr"] + r["cross"]["mrr"]) / 2
                tuning.append({"k": k, "val_mrr": r["all"]["mrr"], "val_cross_mrr": r["cross"]["mrr"],
                               "val_r@50": r["all"]["r@50"], "val_cross_r@50": r["cross"]["r@50"], "objective": obj})
                log.info("%s k=%d: val mrr %.4f, cross mrr %.4f (%.0fs)", name, k, r["all"]["mrr"],
                         r["cross"]["mrr"], time.time() - t0)
            k = max(tuning, key=lambda t: t["objective"])["k"]
            make = factory(data, k=k)
        else:
            k, make = None, factory(data)

        run_dir = ROOT / "runs" / f"{args.prefix}{name.replace(' ', '_')}"
        run_dir.mkdir(parents=True, exist_ok=True)
        results, per_query = {}, {}
        for split in ("val", "test"):
            r = metrics.evaluate(tasks[split], make, data, labels, mode="full", ci=True, per_query=True, device=device)
            per_query[f"{split}_full"] = r.pop("per_query")
            results[f"{split}_full"] = r
        torch.save(per_query, run_dir / "per_query.pt")
        (run_dir / "results.json").write_text(json.dumps(results, indent=2, default=str))
        (run_dir / "config.json").write_text(json.dumps(
            {"heuristic": name, "k": k, "tuning": tuning, "data_dir": str(args.data_dir), "splits_dir": None,
             "split_meta": splits["meta"]}, indent=2))
        t = results["test_full"]
        log.info("%s (k=%s) test: mrr %.4f r@50 %.4f | cross mrr %.4f r@50 %.4f -> %s", name, k, t["all"]["mrr"],
                 t["all"]["r@50"], t["cross"]["mrr"], t["cross"]["r@50"], run_dir)


if __name__ == "__main__":
    main()
