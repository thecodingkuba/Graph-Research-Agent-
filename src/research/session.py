"""The research loop. A judge is called only when gathering training transitions."""

from pathlib import Path
from hashlib import sha256
from dataclasses import asdict
import json
import re
import numpy as np
import torch
from .policy import Decision, PaperGraphSelector


def save_json(path: Path, value):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
    tmp.replace(path)


def render(query, answer, evidence):
    rows = ["# " + query.replace("\n", " "), ""]
    by_id = {e["evidence_id"]: e for e in evidence}
    for field, title in [("findings", "Findings"), ("hypotheses", "Research directions")]:
        if not answer[field]:
            continue
        rows += ["## " + title, ""]
        for item in answer[field]:
            papers = list(dict.fromkeys(by_id[r]["paper_id"] for r in item["refs"]))
            links = " ".join(f"[{p}](https://openalex.org/{p})" for p in papers)
            rows += [item["text"] + " " + links, ""]
    if answer["limitations"]:
        rows += ["## Open questions", ""] + ["- " + s for s in answer["limitations"]] + [""]
    if evidence:
        rows += ["## Source excerpts", ""]
        for e in evidence:
            rows += [
                f"**{e['evidence_id']}. [{e['title']}](https://openalex.org/{e['paper_id']})**",
                "",
                "> " + e["excerpt"].replace("\n", " "),
                "",
            ]
    return "\n".join(rows)


def run_session(
    corpus,
    llm,
    query,
    method,
    budget,
    *,
    policy=None,
    train=False,
    seed=0,
    fixed_budget=False,
    output=None,
    checkpoints=(),
    shared_rankers=None,
    focused_retry=False,
):
    if not query.strip() or budget < 1:
        raise ValueError("Provide a nonempty research question and a positive reading budget")
    if train and policy is None:
        raise ValueError("Training requires a policy")
    if policy is not None and method != "gnn":
        raise ValueError("The PPO comparison uses adaptive fused text + GNN candidates")
    rng = np.random.default_rng(seed)
    initial_tokens = llm.tokens
    adaptive = method in ("gnn", "text", "walk", "citation")
    screened = (
        corpus.protocol in ("screened-v3", "focused-v4", "concept-v5", "topic-v6", "grounded-v7")
        and adaptive
    )
    phrases = llm.focus(query) if screened else ()
    groups = ()
    if screened and corpus.protocol == "concept-v5":
        groups = llm.intent(query)
    elif (
        screened
        and corpus.protocol in ("topic-v6", "grounded-v7")
        and (focused_retry or re.search(r"[.!?]\s+\S", query))
    ):
        from .lexical import normalize_concepts

        groups = normalize_concepts(llm.intent(query))
    anchors = (
        corpus.anchors_for(query, phrases, groups)
        if method in ("gnn", "gnn-fixed", "text", "text-fixed", "walk", "citation")
        else corpus.ordered(corpus.x @ corpus.encode(query), corpus.eligible, 5)
    )
    evidence, events, trajectory = [], [], []
    read, gap, fixed = set(), query, None
    stop = "read budget"
    briefs = {}
    state = {
        "query": query,
        "retrieval_protocol": corpus.protocol,
        "model": llm.model,
        "method": method,
        "selector": "ppo" if policy else "rank",
        **({"selector_schema": policy.schema} if isinstance(policy, PaperGraphSelector) else {}),
        "cutoff": corpus.cutoff,
        "corpus_size": len(corpus.ids),
        "read_budget": budget,
        "seed": seed,
        "initial_anchors": [corpus.ids[i] for i in anchors],
        "training": train,
        "focus_terms": list(phrases),
        "focused_retry": focused_retry,
        "required_concepts": groups,
        "steps": events,
        "evidence": evidence,
        "briefs": briefs,
    }

    def persist():
        state["tokens"] = llm.tokens - initial_tokens
        if output:
            save_json(output / "trace.json", state)

    persist()
    for step in range(budget):
        if not method.endswith("-fixed") and (step or method in ("gnn", "text", "citation", "walk")):
            recent = [
                {"search": event["gap"], "title": event["title"], "excerpts": len(event["evidence_ids"])}
                for event in events[-5:]
            ]
            gap = llm.gap(query, evidence, gap, recent)
            if step and not gap and not fixed_budget and not train:
                stop = "planner found no further gap"
                break
            gap = gap or query
        recovery = screened and len(events) >= 2 and all(not e["evidence_ids"] for e in events[-2:])
        if recovery or (focused_retry and len(events) and not events[-1]["evidence_ids"]):
            gap = query
        if fixed is None:
            shortlist = corpus.shortlist(
                query, gap, anchors, read, method, rng, phrases=phrases, groups=groups
            )
            if method.endswith("-fixed"):
                fixed = shortlist
        else:
            shortlist = fixed
            shortlist.nodes = [i for i in shortlist.nodes if i not in read]
        if not shortlist.nodes:
            stop = "candidate pool exhausted"
            break
        screened_types = {}
        if screened:
            offered = list(shortlist.nodes)
            ratings = llm.screen(query, gap, [corpus.titles[i] for i in offered])
            if focused_retry:
                ratings = {i: k for i, k in ratings.items() if k == "direct"}
            if not ratings:
                # A fresh lexical search supplies a second set of titles before abstention.
                excluded = read.union(offered)
                shortlist = corpus.shortlist(
                    query, query, anchors, excluded, method, rng, phrases=phrases, groups=groups
                )
                offered = list(shortlist.nodes)
                ratings = llm.screen(query, query, [corpus.titles[i] for i in offered]) if offered else {}
                if focused_retry:
                    ratings = {i: k for i, k in ratings.items() if k == "direct"}
            if not ratings:
                stop = "no relevant title after two candidate pools"
                break
            screened_types = {offered[j]: kind for j, kind in ratings.items()}
            # Keep rank fusion as the deterministic tie-break within each screened group.
            shortlist.nodes = [
                i for kind in ("direct", "bridge") for i in offered if screened_types.get(i) == kind
            ]
            if corpus.protocol in ("focused-v4", "concept-v5", "topic-v6", "grounded-v7"):
                direct = [offered[j] for j, kind in ratings.items() if kind == "direct"]
                bridges = [offered[j] for j, kind in ratings.items() if kind == "bridge"]
                shortlist.nodes = direct[:4] or bridges[:2]
            if focused_retry:
                shortlist.nodes = shortlist.nodes[:4]
        decision = None
        if policy is not None:
            remaining = (budget - step) / budget
            if isinstance(policy, PaperGraphSelector):
                features = policy.candidate_features(corpus, query, gap, shortlist, read, remaining)
            elif hasattr(policy, "candidate_features"):
                features = policy.candidate_features(
                    corpus, query, gap, shortlist, read, remaining, anchors=anchors
                )
            else:
                features = corpus.features(query, gap, shortlist, read, remaining)
            with torch.no_grad():
                dist, value = policy(features)
                action = dist.sample() if train else dist.logits.argmax()
                decision = Decision(features, int(action), float(dist.log_prob(action)), float(value), 0)
            pick = shortlist.nodes[decision.action]
        else:
            pick = shortlist.nodes[0]
        if shared_rankers and step in (0, 5):
            shared_rankers(step, query, gap, anchors.copy(), read.copy(), evidence.copy())
        abstract = corpus.abstracts[pick]
        spans = llm.read(query, gap, corpus.ids[pick], corpus.titles[pick], abstract)
        new = []
        for span in spans:
            if not span.excerpt or abstract[span.start : span.end] != span.excerpt:
                raise ValueError("Reader produced an unverified source span")
            new.append(
                {
                    "evidence_id": len(evidence) + len(new) + 1,
                    "paper_id": corpus.ids[pick],
                    "title": corpus.titles[pick],
                    "abstract_sha256": sha256(abstract.encode()).hexdigest(),
                    **asdict(span),
                }
            )
        event = {
            "step": step + 1,
            "gap": gap,
            "picked": corpus.ids[pick],
            "title": corpus.titles[pick],
            "bank_size_before": len(evidence),
            "selection": {
                "mode": "ppo_sample" if train else "ppo_argmax" if policy else "ranked",
                "shortlist_rank": shortlist.nodes.index(pick) + 1,
                **({"action_probabilities": dist.probs.tolist()} if isinstance(policy, PaperGraphSelector) else {}),
                "recovery": recovery,
                "title_assessment": screened_types.get(pick),
            },
            "anchors_before": [corpus.ids[i] for i in anchors],
            "shortlist": [
                {
                    "id": corpus.ids[i],
                    "score": shortlist.scores[i],
                    "ranks": {r: a[i] for r, a in shortlist.ranks.items() if i in a},
                }
                for i in shortlist.nodes
            ],
            "evidence_ids": [e["evidence_id"] for e in new],
        }
        if train:
            reward, reason = llm.judge(query, evidence, new)
            decision.reward = reward
            trajectory.append(decision)
            event.update(reward=reward, reward_reason=reason)
        read.add(pick)
        evidence.extend(new)
        if new and pick not in anchors:
            anchors.append(pick)
        events.append(event)
        persist()
        if step + 1 in checkpoints:
            briefs[str(step + 1)] = llm.write(query, evidence)
            persist()
    state["stop_reason"] = stop
    if not train:
        answer = briefs.get(str(len(read))) or llm.write(query, evidence)
        state["answer"] = answer
        if output:
            (output / "brief.md").write_text(render(query, answer, evidence))
    persist()
    return state, trajectory
