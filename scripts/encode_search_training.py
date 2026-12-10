"""Cache the frozen features once per query/title pair for all three PPO seeds."""

import argparse
import json
import sys
import time
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.research.search_selector import SearchEncoder


def encode_rows(encoder, rows, batch_size):
    queries = []
    titles = []
    for r in rows:
        for d in r["documents"]:
            queries.append(r["query"])
            titles.append(d["title"])
    vectors = []
    for i in range(0, len(titles), batch_size):
        vectors.append(encoder.pairs(queries[i : i + batch_size], titles[i : i + batch_size]).half())
    return torch.cat(vectors).reshape(len(rows), 10, -1)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run", type=Path, default=Path("runs/scaled_search_20261209"))
    p.add_argument("--device", default="cpu")
    p.add_argument("--model", type=Path, default=Path.home() / ".cache/graph-research-agent/title-reranker")
    p.add_argument("--batch-size", type=int, default=96)
    args = p.parse_args()
    torch.set_num_threads(3)
    encoder = SearchEncoder(args.model, args.device)
    for split in ("test", "val", "train"):
        digest = json.loads((args.run / "manifest.json").read_text())["splits"][split]["sha256"]
        rows = [json.loads(l) for l in (args.run / f"{split}.jsonl").read_text().splitlines()]
        cache = args.run / "features" / digest
        cache.mkdir(exist_ok=True, parents=True)
        for i in range(0, len(rows), 256):
            f = cache / f"{i:06d}.pt"
            if f.exists():
                continue
            x = encode_rows(encoder, rows[i : i + 256], args.batch_size)
            tmp = f.with_suffix(".tmp")
            torch.save(x, tmp)
            tmp.replace(f)
            print(split, i + len(x), len(rows), time.time(), flush=True)


if __name__ == "__main__":
    main()
