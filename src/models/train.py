"""Training loop for the reference-prediction models.

Each training task (target year y) contributes its positives (u -> v, u published in y, v in
G_{y-1}). For every step, a minibatch of positives is drawn from one year. The encoder runs
full-batch on that year's snapshot, so a query never sees its own edges. Each positive gets
`num_neg` fresh negatives from G_{y-1}. A share `neg_cross_frac` of them comes from papers whose
label differs from the query's, mirroring the evaluation.

With `query_knn = k > 0`, every paper published in the target year also receives k pseudo-edges
from its k most similar papers in G_{y-1} (SciBERT cosine on the raw features, the same rule as
the kNN heuristics in src/eval/baselines.py). The edges point only into the new papers, so the
embeddings of G_{y-1} papers (the candidates) are unchanged, and no citation of a target-year
paper is used. A 2-layer encoder then sees query -> similar papers -> their references.
"""

from __future__ import annotations

import copy
import json
import logging
import time
from dataclasses import dataclass
from pathlib import Path

import torch
import torch.nn.functional as F
from torch import Tensor
from torch_geometric.data import Data
from torch_geometric.utils import to_undirected

from ..data.splits import LinkTask, snapshot
from ..eval import metrics
from .gnn import LinkModel

log = logging.getLogger(__name__)


@dataclass
class YearGraph:
    """Everything a task needs on the device: snapshot edges and candidate pools."""
    task: LinkTask
    edge_index: Tensor
    pool: Tensor  # nodes of G_{y-1}
    cross_pool: dict  # label -> nodes of G_{y-1} with a different known label
    in_degree: Tensor  # [N] citations received inside G_{y-1} (0 for papers outside it)
    num_knn_edges: int = 0  # pseudo-edges added into the target-year papers


@torch.no_grad()
def query_knn_edges(data: Data, year: int, k: int, device="cpu", chunk: int = 2048) -> Tensor:
    """[2, Q*k] edges (similar paper -> new paper) for every paper published in `year`.

    Similar papers come from G_{year-1} only, ranked by cosine similarity of the raw SciBERT features.
    """
    new = torch.nonzero(data.year == year).flatten()
    pool = torch.nonzero(data.year <= year - 1).flatten()
    if k <= 0 or not len(new) or not len(pool):
        return torch.zeros(2, 0, dtype=torch.long)
    z = F.normalize(data.x.float().to(device), dim=1)
    zp, k = z[pool.to(device)], min(k, len(pool))
    nbrs = torch.cat([(z[new[i: i + chunk].to(device)] @ zp.T).topk(k, dim=1).indices.cpu()
                      for i in range(0, len(new), chunk)])
    return torch.stack([pool[nbrs].flatten(), new.repeat_interleave(k)])


def year_graph(data: Data, task: LinkTask, labels: Tensor, direction: str, device,
               query_knn: int = 0) -> YearGraph:
    snap = snapshot(data, task.snapshot_year)
    ei = snap.edge_index
    in_degree = torch.bincount(ei[1], minlength=data.num_nodes)  # before any direction change
    if direction == "undirected":
        ei = to_undirected(ei, num_nodes=data.num_nodes)
    elif direction == "reverse":  # messages flow cited -> citing
        ei = ei.flip(0)
    elif direction != "directed":  # citing -> cited: a paper aggregates the papers that cite it
        raise ValueError(f"unknown direction {direction!r}")
    knn = query_knn_edges(data, task.year, query_knn, device)
    ei = torch.cat([ei, knn], dim=1)
    pool = torch.nonzero(snap.node_mask).flatten()
    pl = labels[pool]
    cross = {int(l): pool[(pl >= 0) & (pl != l)].to(device) for l in torch.unique(labels).tolist() if l >= 0}
    return YearGraph(task, ei.to(device), pool.to(device), cross, in_degree.to(device), knn.size(1))


def sample_negatives(yg: YearGraph, u: Tensor, labels: Tensor, num_neg: int, cross_frac: float,
                     gen: torch.Generator) -> Tensor:
    """[len(u), num_neg] negatives. Accidental true citations are rare and are not filtered."""
    dev = yg.pool.device
    idx = torch.randint(len(yg.pool), (len(u), num_neg), generator=gen).to(dev)
    neg = yg.pool[idx]
    n_cross = int(round(num_neg * cross_frac))
    if n_cross:
        lu = labels[u]
        for l, cp in yg.cross_pool.items():
            rows = torch.nonzero(lu == l).flatten()
            if len(rows) and len(cp):
                pick = torch.randint(len(cp), (len(rows), n_cross), generator=gen).to(dev)
                neg[rows, :n_cross] = cp[pick]
    return neg


def make_score_fn_factory(model: LinkModel, data: Data, graphs: dict[int, YearGraph], device, chunk: int = 4096):
    """Adapter to src.eval.metrics.evaluate: embeddings on G_{y-1}, then decoder scores."""
    x, year = data.x.to(device), data.year.to(device)

    @torch.no_grad()
    def make(task: LinkTask):
        model.eval()
        yg = graphs[task.year]
        z = model.encode(x, year, yg.edge_index, task.year, yg.in_degree)

        def score(query: Tensor, candidates: Tensor) -> Tensor:
            return model.decoder.score(z[query.to(device)], z, candidates.to(device), chunk)
        return score
    return make


def train(model: LinkModel, data: Data, splits: dict, labels: Tensor, *, epochs: int = 50,
          lr: float = 1e-3, weight_decay: float = 1e-5, batch_size: int = 1024, num_neg: int = 5,
          neg_cross_frac: float = 0.5, direction: str = "undirected", eval_every: int = 1,
          patience: int = 5, seed: int = 0, device: str = "cpu", query_knn: int = 0,
          checkpoint_dir: Path | None = None) -> dict:
    """Train on splits['tasks']['train'], select on val full-ranking MRR. Returns history + best state."""
    torch.manual_seed(seed)
    gen = torch.Generator().manual_seed(seed)
    model.to(device)
    labels_dev = labels.to(device)
    tasks = splits["tasks"]
    graphs = {t.year: year_graph(data, t, labels, direction, device, query_knn)
              for name in ("train", "val") for t in tasks.get(name, [])}
    x, year = data.x.to(device), data.year.to(device)
    opt = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=weight_decay)
    make_score = make_score_fn_factory(model, data, graphs, device)

    history, best, best_state, bad = [], -1.0, None, 0
    if checkpoint_dir is not None:
        if str(device) != "cpu":
            raise ValueError("Epoch recovery currently supports CPU fits")
        path = checkpoint_dir / "fit-state.pt"
        if path.exists():
            saved = torch.load(path, map_location="cpu", weights_only=True)
            model.load_state_dict(saved["model"])
            opt.load_state_dict(saved["optimizer"])
            gen.set_state(saved["sampler_rng"])
            torch.set_rng_state(saved["torch_rng"])
            history, best, best_state, bad = (saved[k] for k in ("history","best","best_state","bad"))
    for epoch in range(len(history) + 1, epochs + 1):
        if patience and bad >= patience:
            break
        t0 = time.time()
        model.train()
        # One epoch = every training positive once, in minibatches drawn from a single year.
        batches = []
        for t in tasks["train"]:
            perm = torch.randperm(t.pos.size(1), generator=gen)
            batches += [(t.year, perm[i: i + batch_size]) for i in range(0, len(perm), batch_size)]
        order = torch.randperm(len(batches), generator=gen).tolist()
        total, count = 0.0, 0
        for bi in order:
            y, idx = batches[bi]
            yg = graphs[y]
            u, v = yg.task.pos[:, idx].to(device)
            neg = sample_negatives(yg, u, labels_dev, num_neg, neg_cross_frac, gen)
            z = model.encode(x, year, yg.edge_index, y, yg.in_degree)
            pos_logit = model.decoder(z[u], z[v])
            neg_logit = model.decoder(z[u].repeat_interleave(num_neg, 0), z[neg.flatten()])
            loss = (F.binary_cross_entropy_with_logits(pos_logit, torch.ones_like(pos_logit))
                    + F.binary_cross_entropy_with_logits(neg_logit, torch.zeros_like(neg_logit)))
            opt.zero_grad()
            loss.backward()
            opt.step()
            total += loss.item() * len(idx)
            count += len(idx)
        rec = {"epoch": epoch, "loss": total / max(count, 1), "time": time.time() - t0}
        if eval_every and epoch % eval_every == 0 and tasks.get("val"):
            res = metrics.evaluate(tasks["val"], make_score, data, labels, mode="full", device=device)
            rec.update({"val_mrr": res["all"]["mrr"], "val_cross_mrr": res.get("cross", {}).get("mrr")})
            if rec["val_mrr"] > best:
                best, bad = rec["val_mrr"], 0
                best_state = copy.deepcopy(model.state_dict())
            else:
                bad += 1
        history.append(rec)
        if checkpoint_dir is not None:
            tmp = checkpoint_dir / "fit-state.tmp"
            torch.save(dict(model=model.state_dict(), optimizer=opt.state_dict(), sampler_rng=gen.get_state(),
                            torch_rng=torch.get_rng_state(), history=history, best=best,
                            best_state=best_state, bad=bad), tmp)
            tmp.replace(path)
            tmp = checkpoint_dir / "fit-history.tmp"
            tmp.write_text(json.dumps(history, indent=2))
            tmp.replace(checkpoint_dir / "fit-history.json")
        log.info("epoch %d  " + "  ".join(f"{k} {v:.4f}" for k, v in rec.items() if k != "epoch"
                                          and v is not None), epoch)
        if patience and bad >= patience:
            log.info("early stopping: val MRR has not improved for %d evaluations", patience)
            break
    if best_state is not None:
        model.load_state_dict(best_state)
    return {"history": history, "best_val_mrr": best, "graphs": graphs, "make_score": make_score}


def feature_stats(data: Data, last_train_year: int) -> tuple[Tensor, Tensor]:
    """Mean / std of SciBERT features over training-era papers only (no val/test statistics)."""
    x = data.x[data.year <= last_train_year]
    return x.mean(0), x.std(0).clamp(min=1e-6)


def add_eval_graphs(graphs: dict, data: Data, tasks: list[LinkTask], labels: Tensor, direction: str, device,
                    query_knn: int = 0):
    for t in tasks:
        if t.year not in graphs:
            graphs[t.year] = year_graph(data, t, labels, direction, device, query_knn)


def pick_device(name: str | None) -> str:
    if name:
        return name
    if torch.cuda.is_available():
        return "cuda"
    if torch.backends.mps.is_available():
        return "mps"
    return "cpu"


__all__ = ["train", "feature_stats", "make_score_fn_factory", "add_eval_graphs", "pick_device", "year_graph",
           "sample_negatives", "query_knn_edges"]
