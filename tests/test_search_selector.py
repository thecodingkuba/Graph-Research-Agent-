from types import SimpleNamespace

import torch

from src.research.search_selector import FEATURES, SCHEMA, SearchCorpus, SearchSelector, from_bundle
from src.research.title_reranker import REVISION


def test_search_selector_starts_at_pretrained_order_and_is_permutation_equivariant():
    selector = SearchSelector()
    x = torch.randn(4, FEATURES)
    dist, value = selector(x)
    assert torch.allclose(dist.probs, (x[:, 0] / 2).softmax(0))
    permutation = torch.tensor([2, 0, 3, 1])
    swapped, swapped_value = selector(x[permutation])
    assert torch.allclose(swapped.probs, dist.probs[permutation])
    assert torch.allclose(swapped_value, value, atol=1e-6)
    copy = from_bundle({"schema": SCHEMA, "encoder_revision": REVISION, "model": selector.state_dict()})
    assert torch.equal(copy(x)[0].probs, dist.probs)


def test_scientific_selector_can_only_see_shortlisted_titles():
    calls = []

    class Encoder:
        def pairs(self, qs, titles):
            calls.append((qs, titles))
            return torch.stack([torch.full((FEATURES,), float(len(t))) for t in titles])

    corpus = SearchCorpus(SimpleNamespace(titles=["a", "bb", "ccc"]), Encoder())
    shortlist = SimpleNamespace(nodes=[2, 0], ranks={})
    first = corpus.features("question", "subtask", shortlist, {1}, 0.6)
    shortlist.nodes.reverse()
    second = corpus.features("question", "other subtask", shortlist, {1}, 0.4)
    assert torch.equal(first[:, :FEATURES].flip(0), second[:, :FEATURES])
    assert first[0, FEATURES] == second[0, FEATURES] == 1
    assert first[1, FEATURES] == second[1, FEATURES] == 0.5
    assert calls == [(["question", "question"], ["ccc", "a"])]


def test_graph_context_starts_at_exact_pretrained_policy_and_can_learn_a_rank_preference():
    static = SearchSelector()
    live = from_bundle(
        {"schema": SCHEMA, "encoder_revision": REVISION, "model": static.state_dict()}, graph=True
    )
    x = torch.randn(2, FEATURES)
    context = torch.zeros(2, 8)
    context[0, 0] = 1
    features = torch.cat([x, context], -1)
    assert torch.equal(static(x)[0].probs, live(features)[0].probs)
    with torch.no_grad():
        live.context_actor[0] = 3
    assert live(features)[0].probs[0] > static(x)[0].probs[0]
