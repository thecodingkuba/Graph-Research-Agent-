"""Embedding advice at the title-selection stage of the existing reading agent."""

from functools import cached_property
import hashlib

import torch

from .language import object_schema
from .session import run_session

SPACES = ("scibert", "mlp", "sage", "gat", "deepwalk")
METHODS = (*SPACES, "joint")
ARMS = ("titles", *(f"{mode}-{method}" for method in METHODS for mode in ("copy", "context")))


class CandidateObserver:
    """Retain the IDs behind a title screen, including any second retrieval attempt."""

    def __init__(self, corpus):
        self.corpus = corpus

    def __getattr__(self, key):
        return getattr(self.corpus, key)

    def shortlist(self, query, gap, anchors, read, method, rng, **kwargs):
        result = self.corpus.shortlist(query, gap, anchors, read, method, rng, **kwargs)
        self.anchors = list(anchors)
        self.read_ids = set(read)
        self.offered = list(result.nodes)
        return result


class EmbeddingAdvice:
    """Compare only candidates on the same feasible, pre-screened reading slate."""

    def __init__(self, corpus, vectors):
        self.corpus = corpus
        self.vectors = vectors

    def scores(self, method, nodes, anchors, read, gap):
        space = self.vectors[method]
        anchors = list(dict.fromkeys(anchors))
        affinity = space[nodes] @ space[anchors].T
        read_columns = [j for j, a in enumerate(anchors) if a in read]
        query_similarity = (space[nodes] @ self.corpus.encode(gap)).tolist() if method == "scibert" else None
        rows = {}
        for i, n in enumerate(nodes):
            usable = [j for j, a in enumerate(anchors) if a != n and space[a].any()]
            closest = max(usable, key=lambda j: float(affinity[i, j]), default=None) if space[n].any() else None
            score = query_similarity[i] if query_similarity is not None else (
                float(affinity[i, closest]) if closest is not None else None
            )
            prior = [float(affinity[i, j]) for j in read_columns if j in usable]
            rows[n] = {
                "score": score,
                "nearest_anchor": self.corpus.ids[anchors[closest]] if closest is not None else None,
                "nearest_evidence_cosine": max(prior) if prior and closest is not None else None,
            }
        ordered = sorted(nodes, key=lambda n: (-(rows[n]["score"] if rows[n]["score"] is not None else -2), self.corpus.ids[n]))
        for pos, n in enumerate(ordered, 1):
            rows[n]["rank"] = pos
        return rows

    @cached_property
    def by_id(self):
        return {pid: i for i, pid in enumerate(self.corpus.ids)}


class ContextScreen:
    """Apply the experimental decision inside the normal grounded title-screen callback."""

    def __init__(self, llm, observer, advice, arm, budget):
        self.llm, self.observer, self.advice = llm, observer, advice
        self.arm, self.budget = arm, budget
        self.evidence, self.decisions = [], []

    def __getattr__(self, key):
        return getattr(self.llm, key)

    def gap(self, query, evidence, previous, reads):
        self.evidence = list(evidence)
        return self.llm.gap(query, evidence, previous, reads)

    def screen(self, query, gap, titles):
        ratings = self.llm.screen(query, gap, titles)
        direct = [i for i, kind in ratings.items() if kind == "direct"][:4]
        bridge = [i for i, kind in ratings.items() if kind == "bridge"][:2]
        indices = direct or bridge
        if not indices:
            return {}
        obs = self.observer
        assert titles == [obs.titles[n] for n in obs.offered]
        nodes = [obs.offered[i] for i in indices]
        mode, _, method = self.arm.partition("-")
        # The order seen by the decision model is independent of all method ranks.
        def key(n):
            return hashlib.sha256((query + "\n" + obs.ids[n]).encode()).digest()
        presented = sorted(nodes, key=key)
        spaces = SPACES if method == "joint" else (method,) if method else ()
        signals = {s: self.advice.scores(s, nodes, obs.anchors, obs.read_ids, gap or query) for s in spaces}
        def rank_sum(n):
            return sum(signals[s][n]["rank"] for s in spaces)
        preferred = min(nodes, key=lambda n: (rank_sum(n), obs.ids[n])) if spaces else None
        options = []
        for n in presented:
            item = {"paper": obs.ids[n], "title": obs.titles[n]}
            for s in spaces:
                record = signals[s][n]
                near = record["nearest_anchor"]
                item[s] = {"rank": record["rank"], "cosine": record["score"],
                           "closest_anchor": obs.titles[self.advice.by_id[near]] if near else None,
                           "similarity_to_prior_evidence": record["nearest_evidence_cosine"]}
                for k in ("cosine", "similarity_to_prior_evidence"):
                    if item[s][k] is not None:
                        item[s][k] = round(item[s][k], 4)
            options.append(item)
        if mode == "copy" or len(presented) == 1:
            pick = preferred if mode == "copy" else presented[0]
        else:
            ids = [obs.ids[n] for n in presented]
            prompt = (
                "Choose the one unread paper most likely to add a concrete answer to the unresolved question. "
                "Use the question, evidence already gathered, and the candidate titles. When embedding signals "
                "are supplied, use them as fallible clues. A similar paper may repeat prior evidence. "
                "A lower-ranked paper may better address the missing mechanism. Select a supplied paper ID."
            )
            payload = {"question": query, "gap": gap, "reads_left": self.budget - len(obs.read_ids),
                       "prior_evidence": self.llm.bank(self.evidence), "candidates": options}
            selected = self.llm.call(prompt, payload, lambda o: ids[ids.index(o["paper"])], 40,
                                     schema=object_schema(paper={"type":"string","enum":ids}))
            pick = self.advice.by_id[selected]
        self.decisions.append({
            "mode": mode, "embedding_method": method or None,
            "screened_order": [obs.ids[n] for n in nodes], "presented_order": [obs.ids[n] for n in presented],
            "candidates": options, "embedding_top": obs.ids[preferred] if preferred is not None else None,
            "selected": obs.ids[pick], "reads_remaining": self.budget - len(obs.read_ids),
        })
        choice = obs.offered.index(pick)
        return {i: ratings[i] for i in [choice, *(j for j in indices if j != choice)]}


def run_context_session(corpus, llm, vectors, query, arm, budgets, output=None):
    if arm not in ARMS or corpus.protocol != "grounded-v7":
        raise ValueError("The embedding-context comparison requires a known arm and grounded-v7")
    observer = CandidateObserver(corpus)
    controller = ContextScreen(llm, observer, EmbeddingAdvice(corpus, vectors), arm, max(budgets))
    state, _ = run_session(observer, controller, query, "citation", max(budgets),
                           fixed_budget=True, checkpoints=budgets, output=output)
    state["selector"] = arm
    for step, choice in zip(state["steps"], controller.decisions, strict=True):
        if step["picked"] != choice["selected"]:
            raise ValueError("Screen decision does not match actual paper read")
        step["selection"].update(mode=arm, shortlist_rank=1 + choice["screened_order"].index(step["picked"]))
        step["embedding_decision"] = choice
    return state
