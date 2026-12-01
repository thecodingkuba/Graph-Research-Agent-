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
