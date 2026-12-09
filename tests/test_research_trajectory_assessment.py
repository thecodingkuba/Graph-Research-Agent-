from types import SimpleNamespace

from src.research.retrieval import Shortlist
from src.research.title_reranker import RerankedCorpus
from src.research.trajectory_assessment import direct_finding


def test_title_reranking_respects_the_read_set_and_required_concepts():
    corpus = SimpleNamespace(
        ids=["a", "b", "c", "d"],
        titles=["old", "keyword overlap", "direct", "unrelated"],
        eligible={0, 1, 2, 3},
        lexical=SimpleNamespace(intersection=lambda groups: [0, 1, 2]),
        shortlist=lambda *args, **kwargs: Shortlist([1], {"question": {1: 1}}, {1: 0.1}),
        text_order=lambda *args: [0, 1, 3, 2],
    )

    class Ranker:
        def scores(self, query, titles):
            assert query == "original question"
            assert titles == ["keyword overlap", "direct"]
            return [-1, 5]

    result = RerankedCorpus(corpus, Ranker()).shortlist(
        "original question", "new gap", [], {0}, "gnn", None, groups=(("x",), ("y",))
    )
    assert set(result.nodes) == {1, 2}
    assert set(result.nodes) == set(result.scores)
    assert 2 in result.ranks["question"]


def test_a_supported_finding_needs_a_verbatim_witness_in_its_own_citation():
    class Judge:
        def call(self, *args, **kwargs):
            return {
                "direct": True,
                "witness": "a different uncited paper reports this",
                "reason": "looks related",
            }

    evidence = {
        1: {"title": "Source", "excerpt": "The measured treatment reduced energy use."},
        2: {"title": "Other", "excerpt": "a different uncited paper reports this"},
    }
    out = direct_finding(
        "Which treatment reduced energy?",
        {"text": "A treatment worked", "refs": [1]},
        evidence,
        Judge(),
        None,
    )
    assert not out["witness_verified"]
    assert not out["direct"]


def test_negative_extractive_margin_vetoes_a_topically_related_claim():
    excerpt = "Changing conditions make an unadapted transport model unreliable."

    class Judge:
        def call(self, *args, **kwargs):
            return {"direct": True, "witness": excerpt, "reason": "relevant topic"}

    extractor = SimpleNamespace(extract=lambda q, e: {"span": "an unadapted transport model", "margin": -0.9})
    out = direct_finding(
        "How can a system detect a change?",
        {"text": excerpt, "refs": [1]},
        {1: {"title": "Transport", "excerpt": excerpt}},
        Judge(),
        extractor,
    )
    assert out["source_judge_direct"]
    assert out["witness_verified"]
    assert not out["direct"]
