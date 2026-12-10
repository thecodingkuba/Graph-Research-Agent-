"""Regression checks for the paired transfer study."""

import copy
import sys
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from confirmatory_statistics import compare, holm
from replicate_lexical_reserve import alternate
from score_confirmatory import agent_measures, retrieval_measures
from src.research.confirmatory import StudySearchCorpus, writer_view
from src.research.retrieval import Shortlist


def test_gold_components_and_exact_paired_inference():
    groups = {"q1": "paper1", "q2": "paper1", "q3": "paper2", "q4": "paper3"}
    left = {"q1": 1, "q2": 1, "q3": 0, "q4": 0}
    right = dict.fromkeys(left, 0)
    result = compare(left, right, groups)
    assert result["groups"] == 3 and result["queries"] == 4
    assert result["delta"] == pytest.approx(1 / 3) and (result["wins"], result["ties"]) == (1, 2)
    assert result["p"] == 1
    with pytest.raises(ValueError):
        compare(left, {"q4": 0}, groups)
    p = {"a": {"p": 0.008}, "b": {"p": 0.03}, "c": {"p": 0.032}}
    holm(p)
    assert [r["holm_p"] for r in p.values()] == pytest.approx([0.024, 0.06, 0.06])


def test_lexical_slots_with_overlaps_and_exhaustion():
    assert alternate(["a", "b", "c"], ["a", "d", "c", "e"]) == ["a", "d", "b", "c", "e"]
    assert alternate([], ["x", "y"]) == ["x", "y"]
    assert retrieval_measures(["a", "b"], {"b", "d"})["recall8"] == 0.5
    assert retrieval_measures(["a", "b"], {"c"})["rr50"] == 0


def test_original_observations_survive_writer_reconstruction():
    trace = {
        "query": "test",
        "evidence": [{"evidence_id": 11}],
        "steps": [
            {"step": 1, "bank_size_before": 0, "evidence_ids": [11]},
            {"step": 2, "bank_size_before": 1, "evidence_ids": []},
        ],
    }
    previous = copy.deepcopy(trace)
    view = writer_view(
        trace,
        [dict(read_step=2, excerpt="quote")],
        SimpleNamespace(write=lambda q, bank: bank[0]["excerpt"]),
    )
    assert trace == previous and view["steps"][0]["evidence_ids"] == []
    assert view["steps"][1]["bank_size_before"] == 0 and view["steps"][1]["evidence_ids"] == [1]
    assert view["answer"] == "quote"


def test_candidate_source_changes_only_fused_retrieval():
    calls = []

    class Source:
        def shortlist(self, *args):
            calls.append(args)
            return Shortlist([3], {}, {})

    combined = StudySearchCorpus(Source(), None, "citation")
    assert combined.shortlist("q", "g", [2], set(), "gnn", None, ("p",), ()).nodes == [3]
    assert calls == [("q", "g", [2], set(), "citation", None, ("p",), ())]


def test_positive_answer_requires_witness_from_labeled_opened_paper():
    r = {"id": "q", "query": "test", "gold": ["a"]}
    papers = pd.DataFrame(
        {"title": ["A", "B"], "abstract": ["four words from A", "four words from B"]}, index=["a", "b"]
    )

    def span(p, i):
        quote = papers.at[p, "abstract"]
        return dict(
            paper_id=p,
            title=p.upper(),
            evidence_id=i,
            start=0,
            end=len(quote),
            excerpt=quote,
            abstract_sha256=sha256(quote.encode()).hexdigest(),
        )

    spans = [span("a", 1), span("b", 2)]
    steps = [
        {"picked": p, "title": p.upper(), "shortlist": [{"id": p}], "selection": {"shortlist_rank": 1}}
        for p in ("a", "b")
    ]
    state = dict(
        steps=steps, evidence=spans, training=False, query="test", read_budget=8, stop_reason="done"
    )

    def grade(idx):
        return dict(
            integrity_errors=[],
            passed=True,
            plausible_read_fraction=1.0,
            released_answer={"findings": [dict(text="x", refs=[idx])]},
            finding_grades=[
                dict(
                    text="x",
                    refs=[idx],
                    direct=True,
                    witness_verified=True,
                    extractive_checks=[{"responds": True}],
                    witness=spans[idx - 1]["excerpt"],
                )
            ],
        )

    bundle = dict(trace=state, original=grade(2), repaired=grade(1), writer_evidence=spans)
    out = agent_measures(bundle, row=r, papers=papers)
    assert out["original"]["ordinary"] == 1 and out["original"]["grounded"] == 0
    assert out["repaired"]["grounded"] == 1
    bundle["writer_evidence"] = copy.deepcopy(spans)
    bundle["writer_evidence"][0]["start"] = 2
    with pytest.raises(AssertionError):
        agent_measures(bundle, row=r, papers=papers)


def test_frozen_answer_projection_for_repeated_grading():
    original = {"query": "q", "steps": [{"step": 1}]}
    evidence = [dict(read_step=1, excerpt="text", evidence_id=1)]
    answer = {"findings": [], "hypotheses": [], "limitations": []}
    view = writer_view(original, evidence, saved_answer=answer)
    assert view["answer"] is answer and view["evidence"] == evidence


def test_fulltext_reader_returns_a_locatable_span_and_can_abstain():
    from src.research.fulltext import best_body_paragraphs, read_paper

    class Extractor:
        def extract(self, q, text):
            return {"span": "red cells", "margin": 2 if "red cells" in text else -1}

    passages = ["metric precision red cells", "training size", "evaluation criteria", "unrelated"]
    assert best_body_paragraphs("metric precision", passages)[0] == 0
    result = read_paper("metric precision", "an overview", passages, Extractor())
    assert result["abstract"]["answer"] == "" and result["expanded"]["passage"] == 0
    start = result["expanded"]["start"]
    assert passages[0][start : start + len("red cells")] == "red cells"


def test_outer_quotes_preserve_exact_source_requirement():
    from src.research.trajectory_assessment import canonical_witness
    quote = "four exact words here"
    sources = [{"excerpt": f"Source says {quote}."}]
    for value in (f"“{quote}”", f'"{quote}"'):
        assert canonical_witness(value, sources) == quote
    for invalid in ("“four different words here”", f'"{quote}', quote + "..."):
        assert canonical_witness(invalid, sources) == invalid
    quoted_source = [{"excerpt": f"The author wrote “{quote}” yesterday."}]
    assert canonical_witness(f"“{quote}”", quoted_source) == f"“{quote}”"
