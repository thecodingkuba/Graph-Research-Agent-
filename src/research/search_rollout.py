"""Run one new scientific-search policy in the project's actual reading environment."""

from dataclasses import asdict
import io

import torch

from .answerability import load_answerability
from .search_selector import SearchCorpus, from_bundle, load_search_encoder
from .session import run_session
from .trajectory_assessment import assess


def research_rollout(corpus, job, weights, llm, directory, generator):
    training = job["search_phase"] == "train"
    if job["arm"] == "ranked":
        selector = None
    else:
        selector = from_bundle(
            torch.load(io.BytesIO(weights), map_location="cpu", weights_only=True), graph=training
        )
        corpus = SearchCorpus(corpus, load_search_encoder("/inputs/title-reranker"))
    if training:
        original = selector.forward

        def sample_policy(features):
            dist, v = original(features)
            dist.sample = lambda: torch.multinomial(dist.probs, 1, generator=generator).squeeze(0)
            return dist, v

        selector.forward = sample_policy
    state, steps = run_session(
        corpus,
        llm,
        job["query"],
        "gnn",
        job["reads"],
        policy=selector,
        train=training,
        fixed_budget=True,
        seed=job["seed"],
        output=directory,
    )
    if training:
        state["answer"] = llm.write(job["query"], state["evidence"])
    report = assess(state, corpus, llm, load_answerability("/inputs/answerability"))
    result = {"job_id": job["id"], "trace": state, "assessment": report}
    if training:
        matched = False
        for step, event in zip(steps, state["steps"], strict=True):
            matched_now = not matched and event["picked"] in job["positive_papers"]
            step.reward += int(matched_now)
            matched = matched or matched_now
        if steps:
            steps[-1].reward += 2 * int(report["passed"])
        buffer = io.BytesIO()
        torch.save([asdict(s) for s in steps], buffer)
        result.update(experience=buffer.getvalue(), clicked_source_read=matched)
    return result
