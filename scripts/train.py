"""Train a reference-prediction model and evaluate it on the temporal splits.

    python scripts/train.py --encoder sage                  # GraphSAGE + MLP decoder (proposal default)
    python scripts/train.py --encoder gat
    python scripts/train.py --encoder mlp                   # text-only baseline, same decoder
    python scripts/train.py --encoder sage --degree --seed 1 --name sage_deg_s1   # + in-degree feature
    python scripts/train.py --data-dir data/processed_50k --encoder sage --name sage_50k
    python scripts/train.py --data-dir data/processed_50k --degree --query-knn 20 --name sage_deg_knn20_s0

Needs <data-dir>/splits from scripts/build_splits.py. Writes runs/<name>/ with config.json,
history.json, results.json, per_query.pt (input to scripts/compare.py) and model.pt, and prints
val/test results next to the sanity baselines.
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
from src.eval import baselines, metrics  # noqa: E402
from src.models import gnn, train as tr  # noqa: E402


def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data-dir", type=Path, default=ROOT / "data" / "processed")
    p.add_argument("--splits-dir", type=Path, default=None, help="default: <data-dir>/splits")
    p.add_argument("--name", default=None, help="run name (default: <encoder>_<decoder>_<timestamp>)")
    p.add_argument("--encoder", choices=gnn.ENCODERS, default="sage")
    p.add_argument("--decoder", choices=gnn.DECODERS, default="mlp")
    p.add_argument("--direction", choices=["undirected", "directed", "reverse"], default="undirected")
    p.add_argument("--no-age", action="store_true", help="drop the paper-age feature")
    p.add_argument("--degree", action="store_true", help="add the snapshot in-degree feature")
    p.add_argument("--aggr", choices=["mean", "sum", "max"], default="mean", help="GraphSAGE aggregation")
    p.add_argument("--query-knn", type=int, default=0,
                   help="pseudo-edges into each new paper from its k most similar earlier papers (0 = off)")
    p.add_argument("--hidden", type=int, default=256)
    p.add_argument("--layers", type=int, default=2)
    p.add_argument("--heads", type=int, default=4)
    p.add_argument("--dropout", type=float, default=0.2)
    p.add_argument("--epochs", type=int, default=50)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--weight-decay", type=float, default=1e-5)
    p.add_argument("--batch-size", type=int, default=1024, help="positives per step")
    p.add_argument("--num-neg", type=int, default=5, help="negatives per positive")
    p.add_argument("--neg-cross-frac", type=float, default=0.5)
    p.add_argument("--patience", type=int, default=5)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--device", default=None)
    p.add_argument("--no-baselines", action="store_true", help="don't print the sanity baselines")
    p.add_argument("--resume-fit", action="store_true", help="checkpoint each CPU epoch and resume an identical fit")
    p.add_argument("--encoder-only", action="store_true", help="export validation-selected weights for research retrieval")
    return p.parse_args()


def main():
    args = parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    log = logging.getLogger("train")
    name = args.name or f"{args.encoder}_{args.decoder}_{time.strftime('%Y%m%d-%H%M%S')}"
    run_dir = ROOT / "runs" / name
    run_dir.mkdir(parents=True, exist_ok=True)
    device = tr.pick_device(args.device)

    data, papers = graph.load_dataset(args.data_dir)
    splits = sp.load_splits(args.splits_dir or args.data_dir / "splits")
    labels = splits["labels"]
    last_train = max(t.year for t in splits["tasks"]["train"])
    mean, std = tr.feature_stats(data, last_train)  # training-era papers only
    if args.resume_fit:
        torch.manual_seed(args.seed)
    model = gnn.LinkModel(mean, std, args.encoder, args.decoder, args.hidden, args.layers, args.heads,
                          args.dropout, use_age=not args.no_age, use_degree=args.degree, aggr=args.aggr)
    config = {**{k: str(v) if isinstance(v, Path) else v for k, v in vars(args).items()},
              "device": device, "split_meta": splits["meta"],
              "parameters": sum(p.numel() for p in model.parameters())}
    cfg_path = run_dir / "config.json"
    if args.resume_fit and cfg_path.exists() and json.loads(cfg_path.read_text()) != config:
        raise ValueError("Saved graph training configuration differs")
    cfg_path.write_text(json.dumps(config, indent=2))
    log.info("Run %s on %s, %d parameters", name, device, config["parameters"])

    out = tr.train(model, data, splits, labels, epochs=args.epochs, lr=args.lr, weight_decay=args.weight_decay,
                   batch_size=args.batch_size, num_neg=args.num_neg, neg_cross_frac=args.neg_cross_frac,
                   direction=args.direction, patience=args.patience, seed=args.seed, device=device,
                   query_knn=args.query_knn, checkpoint_dir=run_dir if args.resume_fit else None)
    tmp = run_dir / "model.pt.tmp"
    torch.save(model.state_dict(), tmp)
    tmp.replace(run_dir / "model.pt")
    (run_dir / "history.json").write_text(json.dumps(out["history"], indent=2))
    if args.encoder_only:
        marker = run_dir / "fit-complete.tmp"
        marker.write_text(json.dumps({"epochs": len(out["history"]), "best_val_mrr": out["best_val_mrr"]}))
        marker.replace(run_dir / "fit-complete.json")
        return

    tr.add_eval_graphs(out["graphs"], data, splits["tasks"]["test"], labels, args.direction, device,
                       args.query_knn)
    methods = {name: out["make_score"]}
    if not args.no_baselines:
        methods.update({"popularity (in-degree)": baselines.popularity(data),
                        "scibert cosine": baselines.text_cosine(data)})
    results, per_query = {}, {}
    for split in ("val", "test"):
        for mode in ("full", "sampled"):
            res = {m: metrics.evaluate(splits["tasks"][split], make, data, labels, mode=mode,
                                       seed=args.seed, ci=True, per_query=m == name, device=device)
                   for m, make in methods.items()}
            per_query[f"{split}_{mode}"] = res[name].pop("per_query")
            results[f"{split}_{mode}"] = res[name]
            print(f"\n{split.upper()} - {mode} ranking")
            print(metrics.format_results(res))
    results["best_val_mrr"] = out["best_val_mrr"]
    torch.save(per_query, run_dir / "per_query.pt")
    (run_dir / "results.json").write_text(json.dumps(results, indent=2, default=str))
    log.info("Saved %s", run_dir)


if __name__ == "__main__":
    main()
