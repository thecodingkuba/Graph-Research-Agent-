"""Simple score functions, used as sanity checks for the evaluation and as reference points.

Each factory takes the task (so it can look at the right snapshot) and returns a ScoreFn
(see src/eval/metrics.py).
"""

from __future__ import annotations

import torch
import torch.nn.functional as F
from torch import Tensor
from torch_geometric.data import Data

from ..data.splits import LinkTask, snapshot
from .metrics import ScoreFn


def pair_scores(zq: Tensor, zc_table: Tensor, candidates: Tensor) -> Tensor:
    """Dot products between query vectors [B, d] and candidate rows of zc_table.

    candidates [C] -> [B, C];  candidates [B, C] -> [B, C].
    """
    zc = zc_table[candidates]
    if candidates.dim() == 1:
        return zq @ zc.T
    return torch.einsum("bd,bcd->bc", zq, zc)


def node_scores(values: Tensor, query: Tensor, candidates: Tensor) -> Tensor:
    """Broadcast a per-node score (e.g. degree) to [B, C]."""
    s = values[candidates].float()
    return s.expand(len(query), -1) if candidates.dim() == 1 else s


def random_scores(data: Data, seed: int = 0):
    def make(task: LinkTask) -> ScoreFn:
        gen = torch.Generator().manual_seed(seed + task.year)

        def score(query, candidates):
            shape = (len(query), candidates.size(-1))
            return torch.rand(shape, generator=gen)
        return score
    return make


def popularity(data: Data):
    """In-degree (citation count) inside the snapshot G_{year-1}. Never uses present-day counts."""
    def make(task: LinkTask) -> ScoreFn:
        snap = snapshot(data, task.snapshot_year)
        indeg = torch.bincount(snap.edge_index[1], minlength=data.num_nodes)
        return lambda query, candidates: node_scores(indeg, query, candidates)
    return make


def text_cosine(data: Data):
    """Cosine similarity of the frozen SciBERT embeddings (no training, no graph)."""
    z = F.normalize(data.x, dim=1)

    def make(task: LinkTask) -> ScoreFn:
        return lambda query, candidates: pair_scores(z[query], z, candidates)
    return make
