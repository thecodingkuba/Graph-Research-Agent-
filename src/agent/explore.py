"""Budgeted literature exploration (proposal §4), simulated on historical citations.

One episode = one research query. The query is a paper q published in the target year y, and the
agent sees only q's text representation and the snapshot G_{y-1}. q's real references are hidden
and are revealed one paper at a time, when the agent reads ("inspects") that paper:

    pool     papers the agent may inspect: every paper of G_{y-1}, or in "cross" mode only the
             papers with a different group label than q (the cross-disciplinary candidates)
    hit      an inspected paper that q actually cites, i.e. a connection that appeared in year y
    budget   number of inspections. The key metric is hits per inspected paper.

At every step the greedy agent inspects the uninspected pool paper with the highest score

    score(v) = base(v)                                     scorer: text cosine, GNN link predictor, ...
             + beta  * mean_{h in hits}   sim(h, v)        relevance feedback from what it found
             - gamma * mean_{m in misses} sim(m, v)        ... and from what turned out irrelevant
             + delta * [v is a citation neighbor of a hit in G_{y-1}]      frontier expansion

base and every sim row are standardized over the pool (z-scores), so beta, gamma and delta are in
units of standard deviations. sim is cosine similarity in the scorer's embedding space.

Strategies are special cases:
    static ranking      beta = gamma = delta = 0    (top-B by the scorer; = precision@B)
    adaptive agent      any of beta, gamma, delta > 0
    random              a scorer with random scores and no feedback

The agent never sees a label it has not paid for: feedback uses only the hit/miss outcome of
inspected papers, and the frontier uses only edges inside G_{y-1}. Decisions do not depend on the
budget, so one episode of length max(budgets) gives every smaller budget as a prefix.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Callable

import numpy as np
import torch
import torch.nn.functional as F
from torch import Tensor
from torch_geometric.data import Data
from torch_geometric.utils import to_undirected

from ..data.splits import LinkTask, snapshot


@dataclass
class Scorer:
    """What a strategy needs for one task (target year).

    score  (query [B], candidates [C]) -> [B, C], higher = more likely cited (src.eval ScoreFn)
    emb    [N, d] node representations used for feedback similarity, or None (no feedback)
    """
    score: Callable[[Tensor, Tensor], Tensor]
    emb: Tensor | None = None


@dataclass
class AgentConfig:
    beta: float = 0.0  # weight of similarity to hits
    gamma: float = 0.0  # weight of similarity to misses
    delta: float = 0.0  # bonus for citation neighbors of hits

    @property
    def adaptive(self) -> bool:
        return bool(self.beta or self.gamma or self.delta)

    def to_dict(self) -> dict:
        return asdict(self)


def _standardize(s: Tensor, valid: Tensor) -> Tensor:
    """Row-wise z-score over valid entries; invalid entries become 0."""
    v = valid.float()
    n = v.sum(1, keepdim=True).clamp(min=1)
    mean = (s * v).sum(1, keepdim=True) / n
    var = (((s - mean) * v) ** 2).sum(1, keepdim=True) / n
    return ((s - mean) / var.sqrt().clamp(min=1e-8)) * v


def _neighbors_csr(data: Data, t: int) -> tuple[np.ndarray, np.ndarray]:
    """Undirected adjacency of G_t as CSR (rowptr, col) over global node ids."""
    ei = to_undirected(snapshot(data, t).edge_index, num_nodes=data.num_nodes)
    order = torch.argsort(ei[0] * data.num_nodes + ei[1])
    src, dst = ei[0][order].numpy(), ei[1][order].numpy()
    rowptr = np.zeros(data.num_nodes + 1, dtype=np.int64)
    np.add.at(rowptr, src + 1, 1)
    return np.cumsum(rowptr), dst


def query_targets(task: LinkTask, labels: Tensor | None, mode: str) -> tuple[Tensor, dict[int, Tensor]]:
    """Queries that have at least one target, and {query: target node ids}.

    mode "all": targets are all of the query's positives. "cross": only positives whose label
    differs from the query's (both labels known).
    """
    u, v = task.pos
    if mode == "cross":
        if labels is None:
            raise ValueError("cross mode needs labels")
        keep = (labels[u] >= 0) & (labels[v] >= 0) & (labels[u] != labels[v])
        u, v = u[keep], v[keep]
    elif mode != "all":
        raise ValueError(f"mode must be 'all' or 'cross', got {mode!r}")
    targets: dict[int, list[int]] = {}
    for a, b in zip(u.tolist(), v.tolist()):
        targets.setdefault(a, []).append(b)
    q = torch.tensor(sorted(targets), dtype=torch.long)
    return q, {k: torch.tensor(t, dtype=torch.long) for k, t in targets.items()}


@torch.no_grad()
def run_episodes(task: LinkTask, scorer: Scorer, data: Data, labels: Tensor | None, cfg: AgentConfig,
                 budget: int = 20, mode: str = "cross", batch_size: int = 256, device="cpu",
                 max_queries: int | None = None, seed: int = 0) -> dict[str, Tensor]:
    """Run one episode per query of `task`.

    Returns {"query": [Q], "num_targets": [Q], "picks": [Q, budget] node ids, "hits": [Q, budget] bool}.
    """
    device = torch.device(device)
    queries, targets = query_targets(task, labels, mode)
    if max_queries is not None and len(queries) > max_queries:
        gen = torch.Generator().manual_seed(seed + task.year)
        queries = queries[torch.randperm(len(queries), generator=gen)[:max_queries]].sort().values
    cand = task.candidates(data)  # all of G_{y-1}
    col = torch.full((data.num_nodes,), -1, dtype=torch.long)
    col[cand] = torch.arange(len(cand))
    cand_dev = cand.to(device)
    lab = labels.to(device) if labels is not None else None
    if cfg.delta:
        rowptr, nbr = _neighbors_csr(data, task.snapshot_year)
    if (cfg.beta or cfg.gamma) and scorer.emb is None:
        raise ValueError("beta/gamma feedback needs a scorer with embeddings")
    emb = F.normalize(scorer.emb.to(device).float(), dim=1) if scorer.emb is not None else None
    emb_c = emb[cand_dev] if emb is not None else None

    out = {"query": [], "num_targets": [], "picks": [], "hits": []}
    for start in range(0, len(queries), batch_size):
        q = queries[start: start + batch_size]
        b, c = len(q), len(cand)
        rows = torch.arange(b, device=device)
        # Pool and targets as [B, C] masks.
        valid = torch.ones(b, c, dtype=torch.bool, device=device)
        if mode == "cross":
            lq, lc = lab[q.to(device)].unsqueeze(1), lab[cand_dev].unsqueeze(0)
            valid = (lq >= 0) & (lc >= 0) & (lq != lc)
        target = torch.zeros(b, c, dtype=torch.bool, device=device)
        tq = [col[targets[int(u)]] for u in q]
        tq = [t[t >= 0] for t in tq]  # targets outside G_{y-1} (col -1) cannot be found
        tr = torch.repeat_interleave(torch.arange(b), torch.tensor([len(t) for t in tq]))
        target[tr.to(device), torch.cat(tq).to(device)] = True
        target &= valid
        if (target.sum(1) == 0).any():  # every kept query has a reachable target by construction
            raise RuntimeError("query without a reachable target")

        base = _standardize(scorer.score(q, cand).to(device).float(), valid)
        sum_hit = torch.zeros(b, c, device=device)
        sum_miss = torch.zeros(b, c, device=device)
        n_hit = torch.zeros(b, 1, device=device)
        n_miss = torch.zeros(b, 1, device=device)
        frontier = torch.zeros(b, c, device=device)
        open_ = valid.clone()  # not yet inspected
        picks, hits = [], []
        for _ in range(budget):
            s = base.clone()
            if cfg.beta:
                s += cfg.beta * sum_hit / n_hit.clamp(min=1)
            if cfg.gamma:
                s -= cfg.gamma * sum_miss / n_miss.clamp(min=1)
            if cfg.delta:
                s += cfg.delta * frontier
            s = s.masked_fill(~open_, float("-inf"))
            pick = s.argmax(1)  # [B] candidate positions
            exhausted = ~open_[rows, pick]  # pool smaller than the budget
            hit = target[rows, pick] & ~exhausted
            open_[rows, pick] = False
            picks.append(torch.where(exhausted, torch.full_like(pick, -1), cand_dev[pick]))
            hits.append(hit)
            if emb is not None and (cfg.beta or cfg.gamma):
                sim = _standardize(emb_c[pick] @ emb_c.T, valid)
                h = hit.float().unsqueeze(1)
                sum_hit += sim * h
                n_hit += h
                sum_miss += sim * (1 - h) * (~exhausted).float().unsqueeze(1)
                n_miss += (1 - h) * (~exhausted).float().unsqueeze(1)
            if cfg.delta and hit.any():
                for r in torch.nonzero(hit).flatten().tolist():
                    g = int(cand[int(pick[r])])
                    nb = col[torch.from_numpy(nbr[rowptr[g]: rowptr[g + 1]])]
                    nb = nb[nb >= 0].to(device)
                    frontier[r, nb] = 1.0
        out["query"].append(q)
        out["num_targets"].append(target.sum(1).cpu())
        out["picks"].append(torch.stack(picks, 1).cpu())
        out["hits"].append(torch.stack(hits, 1).cpu())
    return {k: torch.cat(v) if v else torch.empty(0) for k, v in out.items()}


def episode_metrics(ep: dict[str, Tensor], budgets=(5, 10, 15, 20)) -> dict[str, Tensor]:
    """Per-query metrics at each budget b, in the src.eval per-query format.

    hits@b        connections found in the first b inspections
    eff@b         hits@b / b, connections recovered per inspected paper (the proposal's key metric)
    recall@b      hits@b / number of reachable targets
    success@b     1 if at least one connection was found
    """
    cum = ep["hits"].float().cumsum(1)
    out = {"query": ep["query"], "num_pos": ep["num_targets"].float()}
    for b in budgets:
        h = cum[:, min(b, cum.size(1)) - 1]
        out[f"hits@{b}"] = h
        out[f"eff@{b}"] = h / b
        out[f"recall@{b}"] = h / ep["num_targets"].float()
        out[f"success@{b}"] = (h > 0).float()
    return out


def run_split(tasks: list[LinkTask], make_scorer: Callable[[LinkTask], Scorer], data: Data, labels: Tensor | None,
              cfg: AgentConfig, budgets=(5, 10, 15, 20), mode: str = "cross", **kw) -> dict[str, Tensor]:
    """Episodes for every task of a split, pooled into one per-query table (see episode_metrics)."""
    parts = []
    for task in tasks:
        ep = run_episodes(task, make_scorer(task), data, labels, cfg, max(budgets), mode, **kw)
        parts.append(episode_metrics(ep, budgets))
    return {k: torch.cat([p[k] for p in parts]) for k in parts[0]}
