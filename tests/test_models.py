"""Tests for the encoders, decoders and training loop on the toy graph in conftest.py."""

import sys
from pathlib import Path

import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data import splits as sp  # noqa: E402
from src.eval import metrics  # noqa: E402
from src.models import gnn, train as tr  # noqa: E402


def make_model(data, encoder="sage", decoder="mlp", **kw):
    mean, std = tr.feature_stats(data, 2019)
    return gnn.LinkModel(mean, std, encoder, decoder, hidden=8, heads=2, dropout=0.0, **kw)


def test_mlp_decoder_matches_concat_mlp():
    torch.manual_seed(0)
    dec = gnn.MLPDecoder(4, hidden=6, dropout=0.0)
    z = torch.randn(5, 4)
    # Split first layer == Linear on [z_u || z_v].
    w = torch.cat([dec.src.weight, dec.dst.weight], dim=1)
    ref = dec.out(torch.relu(torch.cat([z[0:1], z[3:4]], 1) @ w.T + dec.src.bias)).squeeze()
    assert dec(z[0:1], z[3:4]).item() == pytest.approx(ref.item(), abs=1e-6)

    q = torch.tensor([0, 1])
    full = dec.score(z[q], z, torch.tensor([2, 3, 4]), chunk=2)
    per = dec.score(z[q], z, torch.tensor([[2, 4], [3, 3]]), chunk=1)
    pairs = dec(z[[0, 0, 0, 1, 1, 1]], z[[2, 3, 4, 2, 3, 4]]).view(2, 3)
    assert torch.allclose(full, pairs, atol=1e-6)
    assert torch.allclose(per, torch.stack([full[0, [0, 2]], full[1, [1, 1]]]), atol=1e-6)


@pytest.mark.parametrize("encoder", gnn.ENCODERS)
def test_query_embedding_ignores_other_papers(toy, encoder):
    """Queries are isolated in G_{y-1}: their embedding depends on their own features only."""
    data, papers = toy
    task = sp.make_splits(data, papers, {"test": [2020]}, num_neg=1)["tasks"]["test"][0]
    yg = tr.year_graph(data, task, sp.node_labels(data, papers), "undirected", "cpu")
    assert not (data.year[yg.edge_index] >= 2020).any()  # no edge touches a 2020 paper
    model = make_model(data, encoder).eval()
    z1 = model.encode(data.x, data.year, yg.edge_index, 2020)
    x2 = data.x.clone()
    x2[:4] += 5.0  # change every snapshot paper
    z2 = model.encode(x2, data.year, yg.edge_index, 2020)
    assert z1.shape == (7, 8)
    assert torch.allclose(z1[4:], z2[4:], atol=1e-5)
    if encoder != "mlp":
        assert not torch.allclose(z1[:4], z2[:4])


def test_sample_negatives(toy):
    data, papers = toy
    labels = sp.node_labels(data, papers)
    task = sp.make_splits(data, papers, {"test": [2020]}, num_neg=1)["tasks"]["test"][0]
    yg = tr.year_graph(data, task, labels, "undirected", "cpu")
    u = torch.tensor([4, 5, 4])
    neg = tr.sample_negatives(yg, u, labels, num_neg=4, cross_frac=0.5, gen=torch.Generator().manual_seed(0))
    assert neg.shape == (3, 4) and (data.year[neg] <= 2019).all()
    assert (labels[neg[:, :2]] != labels[u].unsqueeze(1)).all()  # first half from the other group


@pytest.mark.parametrize("encoder,decoder", [("sage", "mlp"), ("gat", "dot"), ("mlp", "mlp")])
def test_train_end_to_end(toy, encoder, decoder):
    data, papers = toy
    splits = sp.make_splits(data, papers, {"train": [2019], "val": [2020]}, num_neg=1)
    model = make_model(data, encoder, decoder)
    out = tr.train(model, data, splits, splits["labels"], epochs=3, batch_size=2, num_neg=2, patience=0)
    assert len(out["history"]) == 3 and all("val_mrr" in h for h in out["history"])
    res = metrics.evaluate(splits["tasks"]["val"], out["make_score"], data, splits["labels"], mode="sampled")
    assert res["all"]["queries"] == 2 and 0 < res["all"]["mrr"] <= 1
    assert model.training is False  # evaluation leaves the model in eval mode


def test_in_degree_feature_uses_snapshot_only(toy):
    """In-degree counts citations inside G_{y-1} only. Queries (year y) get 0, so nothing leaks."""
    data, papers = toy
    labels = sp.node_labels(data, papers)
    task = sp.make_splits(data, papers, {"test": [2020]}, num_neg=1)["tasks"]["test"][0]
    for direction in ("undirected", "directed", "reverse"):
        yg = tr.year_graph(data, task, labels, direction, "cpu")
        # G_2019 edges: 2 -> 0 and 3 -> 0 (2 -> 5 points to a 2020 paper and is dropped).
        assert yg.in_degree.tolist() == [2, 0, 0, 0, 0, 0, 0]
    model = make_model(data, "sage", use_degree=True).eval()
    h = model.features(data.x, data.year, 2020, yg.in_degree)
    assert h.shape == (7, 8 + 2)
    assert h[0, -1].item() == pytest.approx(torch.log1p(torch.tensor(2.0)).item() / 4)
    with pytest.raises(ValueError):
        model.features(data.x, data.year, 2020)


@pytest.mark.parametrize("aggr", ["mean", "sum", "max"])
def test_train_with_degree_and_aggr(toy, aggr):
    data, papers = toy
    splits = sp.make_splits(data, papers, {"train": [2019], "val": [2020]}, num_neg=1)
    model = make_model(data, "sage", use_degree=True, aggr=aggr)
    out = tr.train(model, data, splits, splits["labels"], epochs=2, batch_size=2, num_neg=2, patience=0)
    res = metrics.evaluate(splits["tasks"]["val"], out["make_score"], data, splits["labels"], mode="full",
                           per_query=True)
    pq = res["per_query"]["all"]
    assert len(pq["query"]) == res["all"]["queries"] and pq["mrr"].mean().item() == pytest.approx(res["all"]["mrr"])


def test_paired_bootstrap_and_mean_over_runs():
    q = torch.tensor([10, 11, 12, 13, 14, 15, 16, 17])
    a = {"query": q, "mrr": torch.tensor([1.0, 0.5, 1.0, 0.5, 1.0, 0.5, 1.0, 0.5])}
    b = {"query": q.flip(0), "mrr": (a["mrr"] - 0.25).flip(0)}  # same queries, different order
    t = metrics.paired_bootstrap(a, b, "mrr", n_boot=2000)
    # Every query improves by exactly 0.25, so the paired CI collapses onto 0.25.
    assert t["diff"] == pytest.approx(0.25) and t["ci"] == pytest.approx((0.25, 0.25)) and t["p"] == 0.0
    assert t["a_wins"] == 1.0 and t["queries"] == 8
    same = metrics.paired_bootstrap(a, a, "mrr", n_boot=200)
    assert same["diff"] == 0.0 and same["p"] == 1.0

    r1 = {"query": torch.tensor([1, 2, 3]), "mrr": torch.tensor([1.0, 0.0, 0.5])}
    r2 = {"query": torch.tensor([3, 1]), "mrr": torch.tensor([0.0, 0.5])}
    m = metrics.mean_over_runs([r1, r2])
    assert m["query"].tolist() == [1, 3] and m["mrr"].tolist() == [0.75, 0.25]


ACCEL = [d for d, ok in (("cuda", torch.cuda.is_available()), ("mps", torch.backends.mps.is_available())) if ok]


@pytest.mark.skipif(not ACCEL, reason="no GPU / MPS device")
@pytest.mark.parametrize("mode", ["full", "sampled"])
def test_evaluate_same_on_every_device(toy, mode):
    """Ranking on the GPU gives exactly the CPU numbers, including random tie-breaking."""
    data, papers = toy
    splits = sp.make_splits(data, papers, {"test": [2019, 2020]}, num_neg=1)
    coarse = lambda task: lambda q, c: (c.float() % 2).expand(len(q), -1) if c.dim() == 1 else (c % 2).float()
    ref = metrics.evaluate(splits["tasks"]["test"], coarse, data, splits["labels"], mode=mode, per_query=True)
    for dev in ACCEL:
        res = metrics.evaluate(splits["tasks"]["test"], coarse, data, splits["labels"], mode=mode, per_query=True,
                               device=dev)
        for s in ("all", "cross"):
            for k, v in ref["per_query"][s].items():
                assert torch.equal(v, res["per_query"][s][k]), (dev, s, k)


def test_query_knn_edges_do_not_leak(toy):
    """Pseudo-edges point from G_{y-1} papers into year-y papers only, so candidates are unchanged."""
    data, papers = toy
    labels = sp.node_labels(data, papers)
    splits = sp.make_splits(data, papers, {"train": [2019], "test": [2020]}, num_neg=1)
    task = splits["tasks"]["test"][0]
    ei = tr.query_knn_edges(data, 2020, k=2)
    new = torch.nonzero(data.year == 2020).flatten()
    assert ei.size(1) == 2 * len(new)
    assert (data.year[ei[0]] <= 2019).all() and (data.year[ei[1]] == 2020).all()
    # each new paper gets its 2 most similar earlier papers
    z = torch.nn.functional.normalize(data.x.float(), dim=1)
    pool = torch.nonzero(data.year <= 2019).flatten()
    for q in new.tolist():
        want = set(pool[(z[q] @ z[pool].T).topk(2).indices].tolist())
        assert set(ei[0, ei[1] == q].tolist()) == want
    base = tr.year_graph(data, task, labels, "undirected", "cpu")
    knn = tr.year_graph(data, task, labels, "undirected", "cpu", query_knn=2)
    assert knn.num_knn_edges == 2 * len(new) and torch.equal(base.in_degree, knn.in_degree)
    model = make_model(data, "sage", use_degree=True).eval()
    with torch.no_grad():
        z0 = model.encode(data.x, data.year, base.edge_index, 2020, base.in_degree)
        z1 = model.encode(data.x, data.year, knn.edge_index, 2020, knn.in_degree)
    assert torch.allclose(z0[pool], z1[pool])  # candidates: identical embeddings
    assert not torch.allclose(z0[new], z1[new])  # new papers now see their neighborhood
    out = tr.train(make_model(data, "sage", use_degree=True), data, splits, labels, epochs=2, batch_size=2,
                   num_neg=1, patience=0, query_knn=2)
    assert out["graphs"][2019].num_knn_edges > 0


def test_graph_epoch_recovery_matches_uninterrupted_fit(toy, tmp_path):
    data, papers = toy
    splits = sp.make_splits(data, papers, {"train":[2019], "val":[2020]}, num_neg=1)
    def fit(epochs, folder):
        torch.manual_seed(4)
        model = make_model(data, "gat", "mlp")
        return tr.train(model, data, splits, splits["labels"], epochs=epochs, batch_size=2, num_neg=2,
                        patience=0, checkpoint_dir=folder)
    a, b = tmp_path/"a", tmp_path/"b"
    a.mkdir()
    b.mkdir()
    fit(2, a)
    fit(1, b)
    fit(2, b)
    direct, resumed = [torch.load(folder/"fit-state.pt", weights_only=True) for folder in (a,b)]
    assert [h["loss"] for h in direct["history"]] == [h["loss"] for h in resumed["history"]]
    assert all(torch.equal(v, resumed["model"][k]) for k,v in direct["model"].items())
