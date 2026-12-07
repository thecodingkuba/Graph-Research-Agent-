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


# --- Classic graph heuristics -------------------------------------------------------------------
# A query paper is new: it has no edges in G_{year-1}. Its neighborhood is therefore defined
# through text, as its k SciBERT-nearest papers in G_{year-1} ("pseudo-neighbors"). The heuristics
# then use only the snapshot graph:
#   common neighbors    CN(q, v) = |kNN(q) ∩ N(v)|
#   Adamic-Adar         AA(q, v) = sum over w in kNN(q) ∩ N(v) of 1 / log(1 + deg(w))
#   PageRank            global PageRank of v in G_{year-1} (citing -> cited), same for every query
#   personalized PR     random walk with restart to kNN(q), on the undirected G_{year-1}
# N(v) and deg are undirected (cites or is cited by). Ties (e.g. CN = 0) are broken at random by
# the evaluation.


def _undirected_adj(data: Data, t: int) -> tuple[Tensor, Tensor]:
    """Sparse symmetric adjacency [N, N] of G_t and the node degrees."""
    from torch_geometric.utils import to_undirected
    ei = to_undirected(snapshot(data, t).edge_index, num_nodes=data.num_nodes)
    n = data.num_nodes
    adj = torch.sparse_coo_tensor(ei, torch.ones(ei.size(1)), (n, n)).coalesce()
    return adj, torch.bincount(ei[0], minlength=n).float()


def _text_knn(data: Data, task: LinkTask, query: Tensor, k: int) -> Tensor:
    """[B, k] indices of each query's k most similar papers (SciBERT cosine) inside G_{year-1}."""
    z = F.normalize(data.x.float(), dim=1)
    pool = task.candidates(data)
    sims = z[query] @ z[pool].T
    return pool[sims.topk(min(k, len(pool)), dim=1).indices]


def _knn_matrix(n: int, knn: Tensor, weights: Tensor | None = None) -> Tensor:
    """Dense [B, N] matrix with knn entries set (to 1 or to weights[node])."""
    m = torch.zeros(len(knn), n)
    vals = torch.ones_like(knn, dtype=torch.float) if weights is None else weights[knn]
    m.scatter_(1, knn, vals)
    return m


def _gather(full: Tensor, candidates: Tensor) -> Tensor:
    """[B, N] node scores -> [B, C] for shared ([C]) or per-query ([B, C]) candidates."""
    return full[:, candidates] if candidates.dim() == 1 else full.gather(1, candidates)


def common_neighbors(data: Data, k: int = 20, adamic_adar: bool = False):
    def make(task: LinkTask) -> ScoreFn:
        adj, deg = _undirected_adj(data, task.snapshot_year)
        w = 1.0 / torch.log1p(deg).clamp(min=1e-6) if adamic_adar else None

        def score(query, candidates):
            m = _knn_matrix(data.num_nodes, _text_knn(data, task, query, k), w)  # [B, N]
            full = torch.sparse.mm(adj, m.T).T  # [B, N]: sum over pseudo-neighbors adjacent to v
            return _gather(full, candidates)
        return score
    return make


def adamic_adar(data: Data, k: int = 20):
    return common_neighbors(data, k, adamic_adar=True)


def _pagerank_iter(adj_t: Tensor, out_deg: Tensor, restart: Tensor, alpha: float, iters: int) -> Tensor:
    """Power iteration for PageRank with restart distribution(s) restart [N, B]; returns [N, B].

    adj_t is the sparse transpose of the transition structure (adj_t[v, u] = 1 for an edge u -> v).
    Mass at nodes without out-edges (dangling) is sent back to the restart distribution.
    """
    p = restart.clone()
    inv = torch.where(out_deg > 0, 1.0 / out_deg.clamp(min=1), torch.zeros_like(out_deg)).unsqueeze(1)
    dangling = (out_deg == 0).float().unsqueeze(1)
    for _ in range(iters):
        p = alpha * (torch.sparse.mm(adj_t, p * inv) + restart * (p * dangling).sum(0, keepdim=True)) \
            + (1 - alpha) * restart
    return p


def pagerank(data: Data, alpha: float = 0.85, iters: int = 50):
    """Global PageRank on G_{year-1} with citing -> cited edges (a paper is important if important
    papers cite it). Uniform restart over the snapshot's papers."""
    def make(task: LinkTask) -> ScoreFn:
        snap = snapshot(data, task.snapshot_year)
        n = data.num_nodes
        ei = snap.edge_index
        adj_t = torch.sparse_coo_tensor(ei.flip(0), torch.ones(ei.size(1)), (n, n)).coalesce()
        out_deg = torch.bincount(ei[0], minlength=n).float()
        restart = snap.node_mask.float().unsqueeze(1) / snap.node_mask.sum()
        pr = _pagerank_iter(adj_t, out_deg, restart, alpha, iters).squeeze(1)
        return lambda query, candidates: node_scores(pr, query, candidates)
    return make


def personalized_pagerank(data: Data, k: int = 20, alpha: float = 0.85, iters: int = 30):
    """Random walk with restart to the query's k text-nearest papers, on the undirected G_{year-1}."""
    def make(task: LinkTask) -> ScoreFn:
        adj, deg = _undirected_adj(data, task.snapshot_year)

        def score(query, candidates):
            restart = _knn_matrix(data.num_nodes, _text_knn(data, task, query, k)).T  # [N, B]
            restart = restart / restart.sum(0, keepdim=True)
            p = _pagerank_iter(adj, deg, restart, alpha, iters).T  # [B, N]
            return _gather(p, candidates)
        return score
    return make


HEURISTICS = {"pagerank": pagerank, "common neighbors": common_neighbors, "adamic-adar": adamic_adar,
              "personalized pagerank": personalized_pagerank}
