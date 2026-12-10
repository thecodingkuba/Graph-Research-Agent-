"""Paired reading sessions and a post-reading evidence-first writer on identical papers."""

import io

import torch
from .answerability import load_answerability
from .search_selector import SearchCorpus, from_bundle, load_search_encoder
from .session import run_session
from .title_reranker import load_reranker
from .trajectory_assessment import assess


def writer_view(state, passages, llm=None, *, saved_answer=None):
    """Build a separate, read-ordered provenance view; keep the agent's original observations."""
    bank = [
        {**p, "evidence_id": i} for i, p in enumerate(sorted(passages, key=lambda p: p["read_step"]), 1)
    ]
    by_step = {p["read_step"]: p["evidence_id"] for p in bank}
    steps = []
    count = 0
    for original in state["steps"]:
        ids = [by_step[original["step"]]] if original["step"] in by_step else []
        steps.append({**original, "bank_size_before": count, "evidence_ids": ids})
        count += len(ids)
    return {
        **state,
        "steps": steps,
        "evidence": bank,
        "answer": saved_answer if saved_answer is not None else llm.write(state["query"], bank),
    }


class StudySearchCorpus(SearchCorpus):
    """Change only the candidate route; keep title features and policy decisions identical."""

    def __init__(self, corpus, encoder, route):
        super().__init__(corpus, encoder)
        self.route = route

    def shortlist(self, query, gap, anchors, read, method, rng, phrases=(), groups=()):
        return self.corpus.shortlist(query, gap, anchors, read, self.route, rng, phrases, groups)


def run(corpus, job, weights, llm):
    from review_read_abstracts import passage_queue

    arm = job["arm"]
    is_wide = arm.startswith("wide-")
    policy = None
    if is_wide:
        policy = from_bundle(torch.load(io.BytesIO(weights), weights_only=True))
        route = {"wide-text": "text", "wide-walk": "walk", "wide-citation": "citation"}.get(arm, "gnn")
        if arm in ("wide-mlp", "wide-gat"):
            corpus.graph = corpus.study_surfaces[arm.removeprefix("wide-")]
        if arm == "wide-walk":
            corpus.walk = corpus.study_surfaces["walk"]
        corpus = StudySearchCorpus(corpus, load_search_encoder("/inputs/title-reranker"), route)
    state, _ = run_session(
        corpus,
        llm,
        job["query"],
        "gnn",
        8,
        policy=policy,
        seed=job["seed"],
        fixed_budget=True,
        wide_policy=is_wide,
    )
    ranker = load_reranker("/inputs/title-reranker")
    passages = (
        passage_queue(state, corpus.paper_index, ranker)["passages_for_review"] if state["steps"] else []
    )
    view = writer_view(state, passages, llm)
    grader = load_answerability("/inputs/answerability")
    return {
        "job_id": job["id"],
        "query_id": job["query_id"],
        "seed": job["seed"],
        "arm": job["arm"],
        "trace": state,
        "original": assess(state, corpus, llm, grader, allow_quoted_witness=False),
        "repaired": assess(view, corpus, llm, grader, allow_quoted_witness=False),
        "writer_evidence": view["evidence"],
        "writer_answer": view["answer"],
    }


def regrade(corpus, job, llm):
    import gzip
    import json
    from pathlib import Path

    with gzip.open(Path("/tmp/frozen-answers") / (job["source"] + ".json.gz"), "rt") as fp:
        frozen = json.load(fp)
    state = frozen["trace"]
    post = writer_view(state, frozen["writer_evidence"], saved_answer=frozen["writer_answer"])
    assert post["evidence"] == frozen["writer_evidence"]
    grader = load_answerability("/inputs/answerability")
    return {
        "job_id": job["id"],
        "source": job["source"],
        "repeat": job["repeat"],
        "original": assess(state, corpus, llm, grader, allow_quoted_witness=False),
        "repaired": assess(post, corpus, llm, grader, allow_quoted_witness=False),
    }
