"""Fit transductive DeepWalk vectors on an undirected historical citation snapshot."""

import argparse
from pathlib import Path
import tempfile
import zlib

from run_research import ROOT
import numpy as np
import torch
from torch_geometric.utils import to_undirected
from src.data.graph import load_dataset


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data-dir", type=Path, default=ROOT / "data/processed_50k")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--cutoff", type=int)
    p.add_argument("--walks", type=int, default=10)
    p.add_argument("--length", type=int, default=40)
    p.add_argument("--seed", type=int, default=0)
    args = p.parse_args()
    if args.walks < 1 or args.length < 2:
        p.error("Use at least one walk of length two or longer")
    if args.out.exists():
        p.error("Choose a new index path")
    from gensim.models import Word2Vec

    data, papers = load_dataset(args.data_dir)
    cutoff = int(data.year.max()) if args.cutoff is None else args.cutoff
    src, dst = data.edge_index
    edges = to_undirected(data.edge_index[:, (data.year[src] <= cutoff) & (data.year[dst] <= cutoff)])
    neighbors = [[] for _ in range(data.num_nodes)]
    for u, v in edges.T.tolist():
        neighbors[u].append(v)
    starts = [i for i, ns in enumerate(neighbors) if ns]
    if not starts:
        p.error("Snapshot has no edges")

    class Walks:
        def __iter__(self):
            rng = np.random.default_rng(args.seed)
            for _ in range(args.walks):
                for start in rng.permutation(starts):
                    node = start
                    path = [str(node)]
                    for _ in range(args.length - 1):
                        ns = neighbors[node]
                        node = ns[rng.integers(len(ns))]
                        path.append(str(node))
                    yield path

    model = Word2Vec(
        sentences=Walks(),
        vector_size=256,
        window=5,
        sg=1,
        hs=1,
        negative=0,
        sample=0,
        epochs=1,
        min_count=1,
        workers=1,
        seed=args.seed,
        shrink_windows=False,
        hashfxn=lambda s: zlib.crc32(s.encode()),
    )
    vectors = torch.zeros(data.num_nodes, 256)
    for node in starts:
        vectors[node] = torch.from_numpy(model.wv[str(node)].copy())
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=args.out.parent) as tmp:
        torch.save(
            {
                "vectors": vectors,
                "cutoff": cutoff,
                "ids": papers.openalex_id.tolist(),
                "walks": args.walks,
                "length": args.length,
                "seed": args.seed,
            },
            tmp.name,
        )
        # Same-filesystem link publishes a complete file and never overwrites a concurrent writer.
        args.out.hardlink_to(tmp.name)
    print(args.out)


if __name__ == "__main__":
    main()
