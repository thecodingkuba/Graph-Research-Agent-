"""Collect real adaptive training states with the frozen reader and a sampled or greedy selector."""

import io
from dataclasses import asdict
import torch
from .search_selector import SearchCorpus, from_bundle, load_search_encoder
from .session import run_session


def collect_native(corpus, job, weights, llm, generator):
    training = job["panel"] == "online-train"
    actor = from_bundle(torch.load(io.BytesIO(weights), weights_only=True))
    corpus = SearchCorpus(corpus, load_search_encoder("/inputs/title-reranker"))
    if training:
        forward = actor.forward

        def reproducible(features):
            dist, v = forward(features)
            dist.sample = lambda: torch.multinomial(dist.probs, 1, generator=generator).squeeze(0)
            return dist, v

        actor.forward = reproducible
    trace, experience = run_session(
        corpus,
        llm,
        job["query"],
        "gnn",
        8,
        policy=actor,
        train=training,
        wide_policy=True,
        fixed_budget=True,
        seed=job["seed"],
    )
    compact = []
    for step in trace["steps"]:
        compact.append(
            dict(
                picked=step["picked"],
                title=step["title"],
                gap=step["gap"],
                shortlist=[n["id"] for n in step["shortlist"]],
                rank=step["selection"]["shortlist_rank"],
                bank_before=step["bank_size_before"],
                new_evidence=step["evidence_ids"],
                gain=step.get("reward"),
                reason=step.get("reward_reason"),
            )
        )
    ret = dict(
        job_id=job["id"],
        query_id=job["query_id"],
        seed=job["seed"],
        steps=compact,
        evidence=[
            {k: e[k] for k in ("paper_id", "evidence_id", "abstract_sha256", "start", "end")}
            for e in trace["evidence"]
        ],
        tokens=trace["tokens"],
    )
    if training:
        buf = io.BytesIO()
        torch.save([asdict(d) for d in experience], buf)
        ret["experience"] = buf.getvalue()
    return ret
