"""Scorers for the exploration agent: factories `make(task) -> Scorer` (see explore.py).

    random_scorer      random scores, no embeddings (random exploration)
    text_scorer        SciBERT cosine; feedback similarity in SciBERT space (semantic top-K)
    degree_scorer      in-degree inside G_{y-1}; feedback in SciBERT space
    gnn_scorer         a trained link predictor from runs/<name>/; feedback in the decoder's
                       candidate space, so "similar to a hit" means "scored like a hit"
    hybrid_scorer      z(gnn) + w * z(text), the proposal's "semantic relevance and predicted
                       graph connections"
"""

from __future__ import annotations

import json
from pathlib import Path

import torch
import torch.nn.functional as F
from torch import Tensor
from torch_geometric.data import Data

from ..data.splits import LinkTask, snapshot
from ..models import gnn
from ..models.train import year_graph
from .explore import Scorer, _standardize


def random_scorer(data: Data, seed: int = 0):
    def make(task: LinkTask) -> Scorer:
        gen = torch.Generator().manual_seed(seed + task.year)
        return Scorer(lambda q, c: torch.rand(len(q), len(c), generator=gen))
    return make


def text_scorer(data: Data):
    x = F.normalize(data.x.float(), dim=1)

    def make(task: LinkTask) -> Scorer:
        return Scorer(lambda q, c: x[q] @ x[c].T, emb=data.x)
    return make


def degree_scorer(data: Data):
    def make(task: LinkTask) -> Scorer:
        indeg = torch.bincount(snapshot(data, task.snapshot_year).edge_index[1], minlength=data.num_nodes).float()
        return Scorer(lambda q, c: indeg[c].expand(len(q), -1), emb=data.x)
    return make


def load_link_model(run_dir: Path, data: Data, device="cpu") -> tuple[gnn.LinkModel, dict]:
    """Rebuild a trained LinkModel from runs/<name>/config.json and model.pt."""
    run_dir = Path(run_dir)
    cfg = json.loads((run_dir / "config.json").read_text())
    d = data.x.size(1)
    model = gnn.LinkModel(torch.zeros(d), torch.ones(d), cfg["encoder"], cfg["decoder"], cfg["hidden"],
                          cfg["layers"], cfg["heads"], cfg["dropout"], use_age=not cfg.get("no_age", False),
                          use_degree=cfg.get("degree", False), aggr=cfg.get("aggr", "mean"))
    state = torch.load(run_dir / "model.pt", map_location="cpu", weights_only=True)
    model.load_state_dict(state)  # includes the training-era feature mean / std
    return model.to(device).eval(), cfg


def gnn_scorer(run_dir: Path, data: Data, labels: Tensor, device="cpu"):
    """Link-predictor scores on G_{y-1}, exactly as in evaluation (src/models/train.py)."""
    model, cfg = load_link_model(run_dir, data, device)
    direction = cfg.get("direction", "undirected")
    x, year = data.x.to(device), data.year.to(device)
    cache: dict[int, tuple[Tensor, Tensor]] = {}  # target year -> (z, emb); the model is frozen

    @torch.no_grad()
    def make(task: LinkTask) -> Scorer:
        if task.year not in cache:
            yg = year_graph(data, task, labels, direction, device)
            z = model.encode(x, year, yg.edge_index, task.year, yg.in_degree)
            # Feedback space: how the decoder sees a node as a *cited* paper.
            cache[task.year] = (z, model.decoder.dst(z) if isinstance(model.decoder, gnn.MLPDecoder) else z)
        z, emb = cache[task.year]

        def score(q, c):
            return model.decoder.score(z[q.to(device)], z, c.to(device)).float()
        return Scorer(score, emb=emb)
    return make


def hybrid_scorer(gnn_make, text_make, text_weight: float = 0.5):
    """z-scored GNN plus text_weight * z-scored text cosine; feedback in the GNN space."""
    def make(task: LinkTask) -> Scorer:
        g, t = gnn_make(task), text_make(task)

        def score(q, c):
            sg = g.score(q, c).float()
            st = t.score(q, c).float().to(sg.device)
            ones = torch.ones_like(sg, dtype=torch.bool)
            return _standardize(sg, ones) + text_weight * _standardize(st, ones)
        return Scorer(score, emb=g.emb)
    return make
