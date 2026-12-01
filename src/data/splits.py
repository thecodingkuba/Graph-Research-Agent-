"""Temporal snapshots and link-prediction splits.

Task: predicting a new paper's references
-----------------------------------------
A paper's reference list is fixed when it is published. So between snapshots G_t and G_{t+1},
pairs of papers that *both* already exist at t gain (almost) no new edges. The edges that
appear in year t+1 are the ones created by papers published in t+1. The task is therefore:

    For a target year y, the observed graph is the snapshot G_{y-1} (papers with year <= y-1
    and the citations among them). Every paper u published in year y that cites at least one
    paper of G_{y-1} is a *query*. Its positives are the papers v in G_{y-1} with u -> v.
    The model sees u's text features and G_{y-1}, never u's edges.

This is the inductive setting of ogbl-citation2. References from u to papers that are not in
G_{y-1} (same-year papers, or "newer" papers dated by a later reprint) are not positives;
their counts are recorded in each task's stats.

Splits (defaults follow the proposal): train targets 2016-2021, validation 2022, test 2023-2024.
The test task for 2024 observes G_2023, which includes the 2023 papers and their citations: at
prediction time those are history. Training must only use train tasks; val/test positives must
never appear in a training graph, and they cannot, since snapshot(G, y-1) excludes year y.

Cross-disciplinary links
------------------------
A citation u -> v is cross-disciplinary when label(u) != label(v), with both labels known.
`cross_label` picks the label: "group" (the OpenAlex selection group, ml vs compbio; the default),
"field" or "subfield". The proposal's "field" label is nearly two-valued and puts some compbio
papers in Pharmacology, so "group" is the cleaner default.

Fixed negatives
---------------
Every task stores `num_neg` fixed negatives per query, sampled uniformly from G_{y-1} minus the
query's positives. A fraction `neg_cross_frac` comes from papers whose label differs from the
query's, the rest from papers with the same label, so the cross-disciplinary subset always has
negatives to rank. Evaluation can also rank against all of G_{y-1} (see src/eval/metrics.py).
Training code should sample fresh negatives instead of reusing the stored ones.
"""

from __future__ import annotations

import copy
import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from torch import Tensor
from torch_geometric.data import Data

CROSS_LABELS = ("group", "field", "subfield")
SPLITS_FILE = "splits.pt"


def node_labels(data: Data, papers: pd.DataFrame, kind: str = "group") -> Tensor:
    """Integer label per node used to define cross-disciplinary links (-1 = unknown)."""
    if kind == "group":
        groups = papers["selection_group"].fillna("").to_numpy()
        vocab = {g: i for i, g in enumerate(sorted({g for g in groups if g}))}
        return torch.tensor([vocab.get(g, -1) for g in groups], dtype=torch.long)
    if kind in ("field", "subfield"):
        return data[kind].clone()
    raise ValueError(f"cross_label must be one of {CROSS_LABELS}, got {kind!r}")


def is_cross(labels: Tensor, u: Tensor, v: Tensor) -> Tensor:
    """True where u and v both have a known label and the labels differ."""
    lu, lv = labels[u], labels[v]
    return (lu >= 0) & (lv >= 0) & (lu != lv)


def snapshot(data: Data, t: int) -> Data:
    """G_t: papers with year <= t and the citation edges between them.

    Node indices stay global, so every tensor lines up with `data` and papers.parquet. Later
    papers stay in `x` but have no edges, and `node_mask` marks the papers of G_t. A message-
    passing model on the snapshot therefore embeds a later (query) paper from its text alone.
    """
    node_mask = data.year <= t
    src, dst = data.edge_index
    keep = (data.edge_year <= t) & node_mask[src] & node_mask[dst]
    snap = copy.copy(data)
    snap.edge_index = data.edge_index[:, keep]
    snap.edge_year = data.edge_year[keep]
    snap.node_mask = node_mask
    snap.snapshot_year = t
    return snap


@dataclass
class LinkTask:
    """Reference prediction for the papers published in `year`, observing G_{year-1}."""

    year: int
    query: Tensor  # [Q] node index of each query paper (sorted)
    pos: Tensor  # [2, P] (query node, cited node), sorted by query then cited node
    neg: Tensor  # [Q, K] fixed negatives, row i belongs to query[i]
    stats: dict = field(default_factory=dict)

    @property
    def snapshot_year(self) -> int:
        return self.year - 1

    def candidates(self, data: Data) -> Tensor:
        """All papers of G_{year-1}: the candidate set for full ranking."""
        return torch.nonzero(data.year <= self.snapshot_year).flatten()

    def to_dict(self) -> dict:
        return {"year": self.year, "query": self.query, "pos": self.pos, "neg": self.neg, "stats": self.stats}


def _sample(rng: np.random.Generator, pool: np.ndarray, size: int, exclude: set) -> np.ndarray:
    """`size` distinct elements of `pool` not in `exclude` (fewer only if the pool is too small)."""
    if size <= 0 or len(pool) == 0:
        return pool[:0]
    draw = rng.choice(pool, size=min(len(pool), size + len(exclude)), replace=False)
    return draw[~np.isin(draw, list(exclude))][:size]


def build_task(data: Data, year: int, labels: Tensor, num_neg: int = 100, neg_cross_frac: float = 0.5,
               seed: int = 0) -> LinkTask:
    t = year - 1
    src, dst = data.edge_index
    from_new = data.year[src] == year
    pos_mask = from_new & (data.year[dst] <= t)
    pos = data.edge_index[:, pos_mask]
    order = np.lexsort((pos[1].numpy(), pos[0].numpy()))
    pos = pos[:, torch.from_numpy(order)]
    query = torch.unique(pos[0])

    # Negatives: per query, `n_cross` from other-label papers, the rest from same-label papers.
    rng = np.random.default_rng([seed, year])
    pool_mask = (data.year <= t).numpy()
    lab = labels.numpy()
    all_pool = np.nonzero(pool_mask)[0]
    known = lab >= 0
    n_cross = int(round(num_neg * neg_cross_frac))
    pos_lists = np.split(pos[1].numpy(), np.cumsum(torch.bincount(pos[0])[query].numpy())[:-1])
    neg = np.empty((len(query), num_neg), dtype=np.int64)
    pools: dict[int, tuple[np.ndarray, np.ndarray]] = {}
    for i, (u, cited) in enumerate(zip(query.tolist(), pos_lists)):
        exclude = set(cited.tolist())
        if lab[u] < 0:
            chosen = _sample(rng, all_pool, num_neg, exclude)
        else:
            if lab[u] not in pools:
                pools[lab[u]] = (np.nonzero(pool_mask & known & (lab != lab[u]))[0],
                                 np.nonzero(pool_mask & (lab == lab[u]))[0])
            cross_pool, same_pool = pools[lab[u]]
            c = _sample(rng, cross_pool, n_cross, exclude)
            s = _sample(rng, same_pool, num_neg - len(c), exclude)
            chosen = np.concatenate([c, s])
            if len(chosen) < num_neg:  # a stratum was too small; top up from everything else
                chosen = np.concatenate([chosen, _sample(rng, all_pool, num_neg - len(chosen),
                                                         exclude | set(chosen.tolist()))])
        if len(chosen) < num_neg:
            raise ValueError(f"year {year}: only {len(chosen)} negatives available for node {u}, "
                             f"need {num_neg}; lower num_neg")
        neg[i] = chosen

    cross = is_cross(labels, pos[0], pos[1])
    stats = {
        "year": year,
        "snapshot_year": t,
        "snapshot_nodes": int(pool_mask.sum()),
        "snapshot_edges": int(((data.edge_year <= t) & (data.year[dst] <= t)).sum()),
        "papers_in_year": int((data.year == year).sum()),
        "queries": len(query),
        "positives": int(pos.size(1)),
        "cross_positives": int(cross.sum()),
        "queries_with_cross_positive": int(torch.unique(pos[0][cross]).numel()),
        "excluded_refs_same_year": int((from_new & (data.year[dst] == year)).sum()),
        "excluded_refs_newer": int((from_new & (data.year[dst] > year)).sum()),
    }
    return LinkTask(year, query, pos, torch.from_numpy(neg), stats)


def default_years(data: Data) -> dict[str, list[int]]:
    first = int(data.year.min()) + 1  # the first year has no earlier snapshot
    return {"train": list(range(first, 2022)), "val": [2022], "test": [2023, 2024]}


def make_splits(data: Data, papers: pd.DataFrame, years: dict[str, list[int]] | None = None,
                num_neg: int = 100, neg_cross_frac: float = 0.5, cross_label: str = "group",
                seed: int = 0) -> dict:
    years = years or default_years(data)
    all_years = [y for ys in years.values() for y in ys]
    if len(all_years) != len(set(all_years)):
        raise ValueError(f"a year appears in more than one split: {years}")
    labels = node_labels(data, papers, cross_label)
    tasks = {name: [build_task(data, y, labels, num_neg, neg_cross_frac, seed) for y in ys]
             for name, ys in years.items()}
    meta = {"years": years, "num_neg": num_neg, "neg_cross_frac": neg_cross_frac,
            "cross_label": cross_label, "seed": seed, "num_nodes": data.num_nodes}
    return {"meta": meta, "labels": labels, "tasks": tasks}


def validate_splits(data: Data, splits: dict) -> list[str]:
    """Raise ValidationError on any inconsistency; return the passed checks."""
    from .validate import ValidationError

    errors, passed = [], []
    edges = set(map(tuple, data.edge_index.t().tolist()))
    yr = data.year.numpy()
    for name, tasks in splits["tasks"].items():
        for task in tasks:
            t, tag = task.snapshot_year, f"{name} {task.year}"
            q, (pu, pv), neg = task.query, task.pos, task.neg

            def check(ok, msg):
                (passed if ok else errors).append(f"[{tag}] {msg}")

            check(bool((data.year[q] == task.year).all()), "every query is published in the target year")
            check(bool((data.year[pv] <= t).all()), "every positive is in the snapshot")
            check(set(zip(pu.tolist(), pv.tolist())) <= edges, "every positive is a real citation")
            expected = {(u, v) for u, v in edges if yr[u] == task.year and yr[v] <= t}
            check(len(expected) == pu.numel(), "positives = all citations from the year into the snapshot")
            check(torch.equal(torch.unique(pu), q), "queries = papers with >= 1 positive")
            check(neg.shape == (len(q), splits["meta"]["num_neg"]), "negatives have shape [Q, num_neg]")
            check(bool((data.year[neg] <= t).all()), "every negative is in the snapshot")
            pos_set = set(zip(pu.tolist(), pv.tolist()))
            check(not any((u, v) in pos_set for u, row in zip(q.tolist(), neg.tolist()) for v in row),
                  "no negative is a positive of its query")
            check(all(len(set(row)) == len(row) for row in neg.tolist()), "negatives are distinct per query")
    if errors:
        raise ValidationError("Split validation failed:\n  - " + "\n  - ".join(errors))
    return passed


def save_splits(out_dir: Path, splits: dict, papers: pd.DataFrame) -> None:
    """splits.pt (tensors), splits_info.json (config + stats) and positives.parquet (readable)."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    torch.save({"meta": splits["meta"], "labels": splits["labels"],
                "tasks": {n: [t.to_dict() for t in ts] for n, ts in splits["tasks"].items()}},
               out_dir / SPLITS_FILE)
    info = {**splits["meta"], "stats": {n: [t.stats for t in ts] for n, ts in splits["tasks"].items()}}
    (out_dir / "splits_info.json").write_text(json.dumps(info, indent=2))
    ids = papers["openalex_id"].to_numpy()
    rows = []
    for name, tasks in splits["tasks"].items():
        for task in tasks:
            u, v = task.pos.numpy()
            rows.append(pd.DataFrame({
                "split": name, "year": task.year, "query_idx": u, "cited_idx": v,
                "query_id": ids[u], "cited_id": ids[v],
                "cross": is_cross(splits["labels"], task.pos[0], task.pos[1]).numpy(),
            }))
    pd.concat(rows, ignore_index=True).to_parquet(out_dir / "positives.parquet", index=False)


def load_splits(out_dir: Path) -> dict:
    raw = torch.load(Path(out_dir) / SPLITS_FILE, weights_only=False)
    raw["tasks"] = {n: [LinkTask(**t) for t in ts] for n, ts in raw["tasks"].items()}
    return raw
