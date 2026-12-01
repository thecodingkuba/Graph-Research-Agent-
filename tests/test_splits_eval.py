"""Tests for temporal snapshots, split construction and ranking metrics on a hand-built graph.

    node  year  group     edges (citing -> cited)
    0     2018  A         0 -> 4   "newer" edge (OpenAlex reprint dating)
    1     2018  B
    2     2019  A         2 -> 0,  2 -> 5 (cites a 2020 paper)
    3     2019  B         3 -> 0 (cross)
    4     2020  A         4 -> 2,  4 -> 1 (cross),  4 -> 6 (same year)
    5     2020  B         5 -> 3
    6     2020  A
"""

import sys
from pathlib import Path

import pandas as pd
import pytest
import torch
from torch_geometric.data import Data

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data import splits as sp  # noqa: E402
from src.data.validate import ValidationError  # noqa: E402
from src.eval import baselines, metrics  # noqa: E402

EDGES = [(0, 4), (2, 0), (2, 5), (3, 0), (4, 2), (4, 1), (4, 6), (5, 3)]
YEARS = [2018, 2018, 2019, 2019, 2020, 2020, 2020]
GROUPS = ["A", "B", "A", "B", "A", "B", "A"]


@pytest.fixture
def toy():
    ei = torch.tensor(EDGES).T
    year = torch.tensor(YEARS)
    lab = torch.tensor([0 if g == "A" else 1 for g in GROUPS])
    data = Data(x=torch.randn(7, 8, generator=torch.Generator().manual_seed(0)), edge_index=ei, year=year,
                edge_year=year[ei[0]], field=lab, subfield=lab, num_nodes=7)
    papers = pd.DataFrame({"node_idx": range(7), "openalex_id": [f"W{i}" for i in range(7)],
                           "year": YEARS, "selection_group": GROUPS})
    return data, papers


def oracle(data):
    true = set(EDGES)

    def make(task):
        def score(q, c):
            c = c.expand(len(q), -1) if c.dim() == 1 else c
            return torch.tensor([[float((u, v) in true) for v in row] for u, row in zip(q.tolist(), c.tolist())])
        return score
    return make


def test_snapshot(toy):
    data, _ = toy
    snap = sp.snapshot(data, 2019)
    assert sorted(map(tuple, snap.edge_index.T.tolist())) == [(2, 0), (3, 0)]
    assert snap.node_mask.tolist() == [True] * 4 + [False] * 3
    assert snap.x.shape == data.x.shape  # global indexing is kept
    assert sp.snapshot(data, 2017).edge_index.size(1) == 0


def test_build_task(toy):
    data, papers = toy
    labels = sp.node_labels(data, papers, "group")
    task = sp.build_task(data, 2020, labels, num_neg=2, neg_cross_frac=0.5)
    assert task.snapshot_year == 2019
    assert task.query.tolist() == [4, 5]
    assert task.pos.T.tolist() == [[4, 1], [4, 2], [5, 3]]
    assert task.stats["excluded_refs_same_year"] == 1 and task.stats["cross_positives"] == 1
    # Query 4 (A): cross negative from {1, 3} \ {1} = 3, same-label negative from {0, 2} \ {2} = 0.
    assert sorted(task.neg[0].tolist()) == [0, 3]
    assert labels[task.neg[1]].tolist().count(0) == 1  # query 5 (B): one negative from A
    assert task.candidates(data).tolist() == [0, 1, 2, 3]

    t19 = sp.build_task(data, 2019, labels, num_neg=1)
    assert t19.pos.T.tolist() == [[2, 0], [3, 0]]
    assert t19.stats["excluded_refs_newer"] == 1  # 2 -> 5
    with pytest.raises(ValueError, match="lower num_neg"):
        sp.build_task(data, 2019, labels, num_neg=2)  # G_2018 has 2 papers, query 2 cites one of them


def test_splits_validate_save_load(toy, tmp_path):
    data, papers = toy
    splits = sp.make_splits(data, papers, {"train": [2019], "test": [2020]}, num_neg=1)
    assert sp.validate_splits(data, splits)
    sp.save_splits(tmp_path, splits, papers)
    loaded = sp.load_splits(tmp_path)
    assert loaded["meta"]["cross_label"] == "group"
    assert torch.equal(loaded["tasks"]["test"][0].pos, splits["tasks"]["test"][0].pos)
    pos = pd.read_parquet(tmp_path / "positives.parquet")
    assert len(pos) == 5 and pos["cross"].sum() == 2

    bad = splits["tasks"]["test"][0]
    bad.neg[0, 0] = 2  # a positive of query 4
    with pytest.raises(ValidationError, match="no negative is a positive"):
        sp.validate_splits(data, splits)
    with pytest.raises(ValueError, match="more than one split"):
        sp.make_splits(data, papers, {"train": [2019], "test": [2019]})


def test_ranking_metrics_by_hand():
    m = metrics.ranking_metrics(torch.tensor([[0.9, 0.8, 0.1, 0.5]]), torch.tensor([[True, False, False, True]]),
                                ks=(1, 5))
    assert m["mrr"].item() == 1.0
    assert m["ap"].item() == pytest.approx((1 + 2 / 3) / 2)
    assert m["p@1"].item() == 1.0 and m["r@1"].item() == 0.5
    assert m["p@5"].item() == pytest.approx(0.4) and m["r@5"].item() == 1.0
    # Invalid candidates are ignored even if scored highest; rows without positives are dropped.
    m = metrics.ranking_metrics(torch.tensor([[9.0, 1.0, 0.0], [1.0, 2.0, 3.0]]),
                                torch.tensor([[False, True, False], [False, False, False]]),
                                valid=torch.tensor([[False, True, True], [True, True, True]]))
    assert m["row"].tolist() == [0] and m["mrr"].item() == 1.0


def test_ties_are_broken_randomly():
    rel = torch.zeros(2000, 10, dtype=torch.bool)
    rel[:, 0] = True  # positive listed first: a deterministic sort would give MRR = 1
    m = metrics.ranking_metrics(torch.zeros(2000, 10), rel, generator=torch.Generator().manual_seed(0))
    expected = sum(1 / r for r in range(1, 11)) / 10
    assert m["mrr"].mean().item() == pytest.approx(expected, abs=0.02)
    with pytest.raises(ValueError, match="NaN"):
        metrics.ranking_metrics(torch.tensor([[float("nan")]]), torch.tensor([[True]]))


@pytest.mark.parametrize("mode", ["full", "sampled"])
def test_evaluate_oracle_and_cross_subset(toy, mode):
    data, papers = toy
    splits = sp.make_splits(data, papers, {"train": [2019], "test": [2020]}, num_neg=1)
    res = metrics.evaluate(splits["tasks"]["test"], oracle(data), data, splits["labels"], mode=mode, ci=True)
    assert res["all"]["queries"] == 2 and res["all"]["positives"] == 3
    assert res["all"]["mrr"] == 1.0 and res["all"]["ap"] == 1.0
    assert res["cross"]["queries"] == 1 and res["cross"]["positives"] == 1  # only 4 -> 1
    assert res["cross"]["ap"] == 1.0 and res["cross"]["ap_ci"] == (1.0, 1.0)
    assert set(res["per_year"]) == {2020}
    assert "cross" in metrics.format_results({"oracle": res})


def test_evaluate_rejects_wrong_shape(toy):
    data, papers = toy
    task = sp.make_splits(data, papers, {"test": [2020]}, num_neg=1)["tasks"]["test"][0]
    with pytest.raises(ValueError, match="shape"):
        metrics.evaluate_task(task, lambda q, c: torch.zeros(len(q)), data)


def test_baselines(toy):
    data, papers = toy
    task = sp.make_splits(data, papers, {"test": [2020]}, num_neg=1)["tasks"]["test"][0]
    q = torch.tensor([4, 5])
    pop = baselines.popularity(data)(task)
    # In-degree inside G_2019 only: node 0 cited twice; the 2020 citations don't count.
    assert pop(q, torch.tensor([0, 1, 2, 3])).tolist() == [[2.0, 0.0, 0.0, 0.0]] * 2
    cos = baselines.text_cosine(data)(task)
    full, per_query = cos(q, torch.tensor([0, 1, 2])), cos(q, torch.tensor([[0, 1], [2, 2]]))
    assert full.shape == (2, 3) and per_query.shape == (2, 2)
    assert torch.allclose(per_query[0], full[0, :2]) and per_query[1, 0] == pytest.approx(full[1, 2].item())
    rnd = baselines.random_scores(data)(task)
    assert rnd(q, torch.tensor([0, 1, 2])).shape == (2, 3)
