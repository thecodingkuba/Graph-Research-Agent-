"""Ranking evaluation for the reference-prediction tasks in src/data/splits.py.

Every model or baseline is wrapped as a *score function*:

    score_fn(query, candidates) -> scores          (higher = more likely to be cited)
        query       LongTensor [B]      node indices of query papers
        candidates  LongTensor [C]      shared candidate list (full ranking)   -> return [B, C]
                    LongTensor [B, C]   one candidate row per query (sampled)  -> return [B, C]

Because each task has its own snapshot, `evaluate` takes a factory `make_score_fn(task)`;
it is called once per task (e.g. to compute GNN embeddings on G_{year-1}).

Modes
  "full"     rank every paper of G_{year-1}. The headline number; cheap at our scale.
  "sampled"  rank the query's positives plus its fixed stored negatives.

Subsets
  "all"      every positive counts.
  "cross"    only candidates whose label differs from the query's label, and only the cross
             positives. Queries with no cross positive are skipped. This answers: "among papers of
             the *other* community, does the model find the ones this paper will cite?"

Metrics, computed per query and macro-averaged over queries
  p@K   hits in top K / K
  r@K   hits in top K / number of positives
  ap    average precision (mean of precision at each positive's rank)
  mrr   1 / rank of the first positive

Ties are broken uniformly at random (seeded), so constant or coarse scores (e.g. degree) get their
expected value instead of benefiting from the order of the candidates.
"""

from __future__ import annotations

from typing import Callable, Iterable

import numpy as np
import torch
from torch import Tensor
from torch_geometric.data import Data

from ..data.splits import LinkTask

ScoreFn = Callable[[Tensor, Tensor], Tensor]
DEFAULT_KS = (1, 5, 10, 20, 50, 100)


def ranking_metrics(scores: Tensor, relevant: Tensor, valid: Tensor | None = None,
                    ks: Iterable[int] = DEFAULT_KS, generator: torch.Generator | None = None) -> dict[str, Tensor]:
    """Per-query metrics for a [B, C] score matrix.

    relevant  [B, C] bool, the positives.
    valid     [B, C] bool, which entries are real candidates (padding / excluded = False).
    Returns {metric: [B'] tensor} for the B' queries with at least one valid positive,
    plus "row" = the index of each kept query in the batch.
    """
    if torch.isnan(scores).any():
        raise ValueError("scores contain NaN")
    dev = scores.device
    scores = scores.float()
    valid = torch.ones_like(relevant, dtype=torch.bool) if valid is None else valid.to(dev)
    relevant = relevant.to(dev) & valid
    scores = scores.masked_fill(~valid, float("-inf"))
    b, c = scores.shape
    # Random tie-breaking: shuffle columns, then a stable sort keeps the shuffled order among ties.
    # The random keys are drawn on the CPU so results are identical on every device.
    perm = torch.rand(b, c, generator=generator).to(dev).argsort(dim=1)
    scores, relevant, valid = scores.gather(1, perm), relevant.gather(1, perm), valid.gather(1, perm)
    order = torch.sort(scores, dim=1, descending=True, stable=True).indices
    hit = relevant.gather(1, order).float()
    n_valid = valid.sum(1)
    npos = hit.sum(1)
    keep = npos > 0
    hit, npos, n_valid = hit[keep], npos[keep], n_valid[keep]
    cum = hit.cumsum(1)
    rank = torch.arange(1, c + 1, dtype=torch.float, device=dev)
    out = {
        "row": torch.nonzero(keep).flatten(),
        "ap": (cum / rank * hit).sum(1) / npos,
        "mrr": 1.0 / (hit.argmax(1).float() + 1),
        "num_pos": npos,
        "num_cand": n_valid.float(),
    }
    for k in ks:
        hits = cum[:, min(k, c) - 1] if c else torch.zeros(len(npos), device=dev)
        out[f"p@{k}"] = hits / k
        out[f"r@{k}"] = hits / npos
    return {k: v.cpu() for k, v in out.items()}


def _pos_by_query(task: LinkTask) -> dict[int, Tensor]:
    u, v = task.pos
    counts = torch.bincount(u)[task.query].tolist()
    return dict(zip(task.query.tolist(), torch.split(v, counts)))


def _sampled_candidates(task: LinkTask) -> tuple[Tensor, Tensor, Tensor]:
    """[Q, M] candidate matrix = positives + stored negatives, padded with -1."""
    pos = _pos_by_query(task)
    width = max((len(p) for p in pos.values()), default=0) + task.neg.size(1)
    cand = torch.full((len(task.query), width), -1, dtype=torch.long)
    rel = torch.zeros_like(cand, dtype=torch.bool)
    for i, u in enumerate(task.query.tolist()):
        p = pos[u]
        cand[i, : len(p)] = p
        cand[i, len(p): len(p) + task.neg.size(1)] = task.neg[i]
        rel[i, : len(p)] = True
    return cand, rel, cand >= 0


@torch.no_grad()
def evaluate_task(task: LinkTask, score_fn: ScoreFn, data: Data, labels: Tensor | None = None,
                  mode: str = "full", ks: Iterable[int] = DEFAULT_KS, batch_size: int = 128,
                  seed: int = 0, device: str | torch.device = "cpu") -> dict[str, dict[str, Tensor]]:
    """Per-query metrics for one task: {subset: {metric: [Q_subset] tensor, "query": node ids}}.

    Sorting and metrics run on `device`; results are identical on every device.
    """
    if mode not in ("full", "sampled"):
        raise ValueError(f"mode must be 'full' or 'sampled', got {mode!r}")
    gen = torch.Generator().manual_seed(seed * 100_003 + task.year)
    subsets = ["all"] + (["cross"] if labels is not None else [])
    collected = {s: [] for s in subsets}

    device = torch.device(device)
    lab = labels.to(device) if labels is not None else None
    if mode == "full":
        cand_all = task.candidates(data)
        col = torch.full((data.num_nodes,), -1, dtype=torch.long)
        col[cand_all] = torch.arange(len(cand_all))
        pos = _pos_by_query(task)
        cand_all_dev = cand_all.to(device)
    else:
        cand_mat, rel_mat, valid_mat = _sampled_candidates(task)

    for start in range(0, len(task.query), batch_size):
        q = task.query[start: start + batch_size]
        if mode == "full":
            scores = score_fn(q, cand_all)
            pq = [col[pos[u]] for u in q.tolist()]
            rows = torch.repeat_interleave(torch.arange(len(q)), torch.tensor([len(p) for p in pq]))
            rel = torch.zeros(len(q), len(cand_all), dtype=torch.bool, device=device)
            rel[rows.to(device), torch.cat(pq).to(device)] = True
            valid = torch.ones_like(rel)
            cand = cand_all_dev.expand(len(q), -1)
        else:
            cand = cand_mat[start: start + batch_size]
            rel, valid = rel_mat[start: start + batch_size], valid_mat[start: start + batch_size]
            scores = score_fn(q, cand.clamp(min=0))
            cand, rel, valid = cand.to(device), rel.to(device), valid.to(device)
        if scores.shape != rel.shape:
            raise ValueError(f"score_fn returned shape {tuple(scores.shape)}, expected {tuple(rel.shape)}")
        scores = scores.detach().float().to(device)
        for s in subsets:
            v = valid
            if s == "cross":
                lq, lc = lab[q.to(device)].unsqueeze(1), lab[cand.clamp(min=0)]
                v = valid & (lq >= 0) & (lc >= 0) & (lq != lc)
            m = ranking_metrics(scores, rel, v, ks, gen)
            m["query"] = q[m.pop("row")]
            collected[s].append(m)

    out = {}
    for s, parts in collected.items():
        keys = parts[0].keys() if parts else ["query"]
        out[s] = {k: torch.cat([p[k] for p in parts]) if parts else torch.empty(0) for k in keys}
    return out


def summarize(per_query: dict[str, Tensor], ci: bool = False, n_boot: int = 1000, seed: int = 0) -> dict:
    """Macro-average per-query metrics. With ci=True, each metric also gets a 95% bootstrap CI."""
    n = len(per_query.get("query", []))
    out = {"queries": n, "positives": int(per_query["num_pos"].sum()) if n else 0}
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, n, size=(n_boot, n)) if ci and n else None
    for k, v in per_query.items():
        if k in ("query", "num_pos", "num_cand"):
            continue
        out[k] = float(v.mean()) if n else float("nan")
        if idx is not None:
            boots = v.numpy()[idx].mean(1)
            out[f"{k}_ci"] = (float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5)))
    return out


def evaluate(tasks: list[LinkTask], make_score_fn: Callable[[LinkTask], ScoreFn], data: Data,
             labels: Tensor | None = None, mode: str = "full", ks: Iterable[int] = DEFAULT_KS,
             batch_size: int = 128, seed: int = 0, ci: bool = False, per_query: bool = False,
             device: str | torch.device = "cpu") -> dict:
    """Evaluate on a split (list of tasks, e.g. test = [2023, 2024]).

    Queries from all tasks are pooled before averaging. Returns
    {subset: summary} plus "per_year": {year: {subset: summary}}. With per_query=True it also
    returns "per_query": {subset: {"query": ids, metric: values}}, the input to paired_bootstrap.
    `device` is where ranking runs (e.g. "cuda" or "mps"); the numbers do not depend on it.
    """
    pooled: dict[str, list] = {}
    per_year = {}
    for task in tasks:
        res = evaluate_task(task, make_score_fn(task), data, labels, mode, ks, batch_size, seed, device)
        per_year[task.year] = {s: summarize(m) for s, m in res.items()}
        for s, m in res.items():
            pooled.setdefault(s, []).append(m)
    out = {}
    for s, parts in pooled.items():
        merged = {k: torch.cat([p[k] for p in parts if k in p]) for k in parts[0]}
        out[s] = summarize(merged, ci=ci, seed=seed)
        if per_query:
            out.setdefault("per_query", {})[s] = merged
    out["per_year"] = per_year
    return out


def mean_over_runs(runs: list[dict[str, Tensor]]) -> dict[str, Tensor]:
    """Average per-query metrics over runs (e.g. seeds) on the queries that all runs share."""
    common = set(runs[0]["query"].tolist())
    for r in runs[1:]:
        common &= set(r["query"].tolist())
    q = torch.tensor(sorted(common), dtype=torch.long)
    out = {"query": q}
    for k in runs[0]:
        if k == "query":
            continue
        vals = []
        for r in runs:
            pos = {int(u): i for i, u in enumerate(r["query"].tolist())}
            vals.append(r[k].float()[[pos[int(u)] for u in q.tolist()]])
        out[k] = torch.stack(vals).mean(0)
    return out


def paired_bootstrap(a: dict[str, Tensor], b: dict[str, Tensor], metric: str = "mrr",
                     n_boot: int = 10_000, seed: int = 0) -> dict:
    """Paired bootstrap over queries for mean(a) - mean(b).

    a and b are per-query results (query ids plus metric values) for the same split and subset.
    Queries are matched by id and resampled jointly, so query difficulty cancels out. This is much
    tighter than comparing two separate CIs. p is the two-sided bootstrap p-value of "no difference".
    """
    ia = {int(u): i for i, u in enumerate(a["query"].tolist())}
    ib = {int(u): i for i, u in enumerate(b["query"].tolist())}
    common = sorted(set(ia) & set(ib))
    if not common:
        raise ValueError("no queries in common")
    va = a[metric].float()[[ia[u] for u in common]].numpy()
    vb = b[metric].float()[[ib[u] for u in common]].numpy()
    d = va - vb
    rng = np.random.default_rng(seed)
    boots = d[rng.integers(0, len(d), size=(n_boot, len(d)))].mean(1)
    p = 2 * min((boots <= 0).mean(), (boots >= 0).mean())
    return {"metric": metric, "queries": len(d), "a": float(va.mean()), "b": float(vb.mean()),
            "diff": float(d.mean()), "ci": (float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))),
            "p": float(min(1.0, p)), "a_wins": float((d > 0).mean()), "b_wins": float((d < 0).mean())}


def format_results(results: dict[str, dict], metrics: Iterable[str] = ("mrr", "ap", "p@10", "r@10", "r@50")) -> str:
    """Table of {method: evaluate() output} with one row per (method, subset)."""
    metrics = list(metrics)
    lines = [f"{'method':<24}{'subset':<8}{'queries':>8}" + "".join(f"{m:>9}" for m in metrics)]
    for name, res in results.items():
        for s in ("all", "cross"):
            if s in res:
                r = res[s]
                lines.append(f"{name:<24}{s:<8}{r['queries']:>8}" + "".join(f"{r.get(m, float('nan')):>9.4f}" for m in metrics))
    return "\n".join(lines)
