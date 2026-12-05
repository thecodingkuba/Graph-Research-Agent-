"""Tests for the exploration agent on the toy graph in conftest.py.

Test year 2020 observes G_2019 = nodes 0-3 with edges 2->0 and 3->0.
Queries: 4 (group A) cites 2 (A) and 1 (B, cross); 5 (group B) cites 3 (B).
"""

import sys
from pathlib import Path

import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.agent import explore as ex, scorers  # noqa: E402
from src.data import splits as sp  # noqa: E402
from src.eval import metrics  # noqa: E402
from src.models import gnn, train as tr  # noqa: E402


def task_and_labels(toy):
    data, papers = toy
    labels = sp.node_labels(data, papers)
    task = sp.make_splits(data, papers, {"test": [2020]}, num_neg=1)["tasks"]["test"][0]
    return data, labels, task


def fixed_scorer(table):
    """Scores from a {node: value} table, same for every query; SciBERT-free embeddings."""
    vals = torch.zeros(7)
    for k, v in table.items():
        vals[k] = v
    emb = torch.eye(7)
    return lambda task: ex.Scorer(lambda q, c: vals[c].expand(len(q), -1).clone(), emb=emb)


def test_query_targets(toy):
    data, labels, task = task_and_labels(toy)
    q, t = ex.query_targets(task, labels, "all")
    assert q.tolist() == [4, 5] and t[4].tolist() == [1, 2] and t[5].tolist() == [3]
    q, t = ex.query_targets(task, labels, "cross")
    assert q.tolist() == [4] and t[4].tolist() == [1]  # 5 has no cross positive


def test_static_strategy_is_ranking(toy):
    data, labels, task = task_and_labels(toy)
    make = fixed_scorer({0: 4.0, 2: 3.0, 1: 2.0, 3: 1.0})
    ep = ex.run_episodes(task, make(task), data, labels, ex.AgentConfig(), budget=4, mode="all")
    assert ep["picks"].tolist() == [[0, 2, 1, 3], [0, 2, 1, 3]]  # top-B by score, never repeats
    assert ep["hits"].tolist() == [[False, True, True, False], [False, False, False, True]]
    m = ex.episode_metrics(ep, budgets=(1, 2, 4))
    assert m["hits@2"].tolist() == [1.0, 0.0] and m["eff@4"].tolist() == [0.5, 0.25]
    assert m["recall@4"].tolist() == [1.0, 1.0] and m["success@1"].tolist() == [0.0, 0.0]


def test_cross_mode_inspects_only_other_group(toy):
    data, labels, task = task_and_labels(toy)
    make = fixed_scorer({0: 4.0, 2: 3.0, 1: 2.0, 3: 1.0})
    ep = ex.run_episodes(task, make(task), data, labels, ex.AgentConfig(), budget=3, mode="cross")
    # Query 4 is group A; the B papers of G_2019 are 1 and 3. Budget > pool -> -1 padding, no hit.
    assert ep["query"].tolist() == [4]
    assert ep["picks"].tolist() == [[1, 3, -1]] and ep["hits"].tolist() == [[True, False, False]]


def test_frontier_bonus_follows_citations(toy):
    """After hitting 2 (whose G_2019 neighbor is 0), delta pulls 0 ahead of 1 and 3."""
    data, labels, task = task_and_labels(toy)
    make = fixed_scorer({2: 4.0, 1: 3.0, 3: 2.0, 0: 0.0})
    static = ex.run_episodes(task, make(task), data, labels, ex.AgentConfig(), budget=2, mode="all")
    agent = ex.run_episodes(task, make(task), data, labels, ex.AgentConfig(delta=10.0), budget=2, mode="all")
    assert static["picks"][0].tolist() == [2, 1]
    assert agent["picks"][0].tolist() == [2, 0]  # 2 was a hit for query 4 -> its neighbor 0 next
    assert agent["picks"][1].tolist() == [2, 1]  # 2 was a miss for query 5 -> no bonus


def test_feedback_moves_toward_hits(toy):
    """With embeddings where 1 is similar to 2, a hit on 2 makes 1 jump ahead of 3."""
    data, labels, task = task_and_labels(toy)
    vals = torch.tensor([0.0, 1.0, 4.0, 2.0, 0, 0, 0])
    emb = torch.eye(7)
    emb[1] = emb[2] + 0.1 * emb[1]
    make = lambda t: ex.Scorer(lambda q, c: vals[c].expand(len(q), -1).clone(), emb=emb)
    static = ex.run_episodes(task, make(task), data, labels, ex.AgentConfig(), budget=2, mode="all")
    agent = ex.run_episodes(task, make(task), data, labels, ex.AgentConfig(beta=5.0), budget=2, mode="all")
    assert static["picks"][0].tolist() == [2, 3]
    assert agent["picks"][0].tolist() == [2, 1] and agent["hits"][0].tolist() == [True, True]
    with pytest.raises(ValueError):
        ex.run_episodes(task, ex.Scorer(make(task).score), data, labels, ex.AgentConfig(beta=1.0), budget=2)


def test_gnn_scorer_matches_evaluation(toy, tmp_path):
    """A model loaded from a run directory scores exactly like the trained model."""
    data, papers = toy
    splits = sp.make_splits(data, papers, {"train": [2019], "val": [2020]}, num_neg=1)
    mean, std = tr.feature_stats(data, 2019)
    model = gnn.LinkModel(mean, std, "sage", "mlp", hidden=8, dropout=0.0, use_degree=True)
    out = tr.train(model, data, splits, splits["labels"], epochs=2, batch_size=2, num_neg=2, patience=0)
    torch.save(model.state_dict(), tmp_path / "model.pt")
    (tmp_path / "config.json").write_text(
        '{"encoder": "sage", "decoder": "mlp", "hidden": 8, "layers": 2, "heads": 4, "dropout": 0.0, '
        '"no_age": false, "degree": true, "aggr": "mean", "direction": "undirected"}')
    task = splits["tasks"]["val"][0]
    s = scorers.gnn_scorer(tmp_path, data, splits["labels"])(task)
    q, c = task.query, task.candidates(data)
    assert torch.allclose(s.score(q, c), out["make_score"](task)(q, c).cpu(), atol=1e-5)
    assert s.emb.shape == (7, 8)
    ep = ex.run_episodes(task, s, data, splits["labels"], ex.AgentConfig(beta=1.0, gamma=0.5, delta=1.0),
                         budget=3, mode="all")
    assert ep["hits"].shape == (2, 3)
    m = ex.run_split([task], scorers.gnn_scorer(tmp_path, data, splits["labels"]), data, splits["labels"],
                     ex.AgentConfig(), budgets=(1, 3), mode="all")
    assert metrics.summarize(m)["queries"] == 2


def test_hybrid_scorer(toy):
    data, labels, task = task_and_labels(toy)
    g = fixed_scorer({0: 4.0, 2: 3.0, 1: 2.0, 3: 1.0})
    t = scorers.text_scorer(data)
    h = scorers.hybrid_scorer(g, t, text_weight=0.0)(task)
    q, c = task.query, task.candidates(data)
    assert torch.equal(h.score(q, c).argsort(1), g(task).score(q, c).argsort(1))  # w=0 -> GNN order
    assert h.emb is not None
    ep = ex.run_episodes(task, h, data, labels, ex.AgentConfig(beta=1.0), budget=2, mode="all")
    assert ep["hits"].shape == (2, 2)
