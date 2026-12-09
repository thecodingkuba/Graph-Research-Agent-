"""Prepare the reader-facing scope and experimental directions from a reviewed evidence bank."""

import re
from .language import object_schema


def qualify_brief(state, llm):
    evidence = {e["evidence_id"]: e for e in state["evidence"]}
    clauses = [part.strip() for part in re.split(r"(?<=[.!?])\s+", state["query"].strip()) if part.strip()]
    coverage = []
    for part in clauses:
        possible = {"type": "array", "maxItems": 2, "items": {"type": "integer", "enum": list(evidence)}}
        proposed = (
            llm.call(
                "Which source sentences explicitly establish an answer to this specific request? "
                "For a requested mechanism, a broadly related system is insufficient. For a constraint, "
                "a source must actually state that it satisfies the constraint. Return an empty list when "
                "none does. Use only the numbered excerpts.",
                {"request": part, "numbered_excerpts": llm.bank(state["evidence"])},
                lambda o: list(dict.fromkeys(o["refs"])),
                70,
                schema=object_schema(refs=possible),
            )
            if evidence
            else []
        )
        refs = []
        for i in proposed:
            if i not in evidence:
                continue
            confirmed = llm.call(
                "Does the provided sentence directly address the mechanism or constraint specified "
                "in the request? Mere topical relevance, an analogy, or silence about a constraint is insufficient.",
                {"request": part, "source_sentence": evidence[i]["excerpt"]},
                lambda o: o["direct"] is True,
                40,
                schema=object_schema(direct={"type": "boolean"}),
            )
            if confirmed:
                refs.append(i)
        coverage.append({"request": part, "direct_excerpt_ids": refs})
    kept, rejected = [], []
    for p in state["answer"]["hypotheses"]:
        text = p["text"]
        generic = re.search(
            r"\bwith (?:the |a )?(?:baseline approaches?|other methods?|existing methods?)\b", text, re.I
        )
        valid = (
            False
            if generic
            else llm.call(
                "Could this be run as a meaningful comparison? Decide whether A and B are separately "
                "defined comparison arms, instead of B being the name of a component of A. Decide whether "
                "the outcome specifies something one could actually measure. Both must hold.",
                {
                    "question": state["query"],
                    "proposed_comparison": text,
                    "sources": [evidence[i]["excerpt"] for i in p["refs"]],
                },
                lambda o: o["different_arms"] is True and o["measurable"] is True,
                60,
                schema=object_schema(different_arms={"type": "boolean"}, measurable={"type": "boolean"}),
            )
        )
        (kept if valid else rejected).append(p)
    return {
        **state,
        "answer": {**state["answer"], "hypotheses": kept},
        "question_coverage": coverage,
        "withheld_proposals": rejected,
    }


def render_scope(coverage):
    rows = ["", "## Coverage of your request", ""]
    for item in coverage:
        ids = item["direct_excerpt_ids"]
        evidence = (
            "Direct support in excerpt" + ("s " if len(ids) > 1 else " ") + ", ".join(map(str, ids)) + "."
            if ids
            else "No retained excerpt directly establishes this."
        )
        rows.append(f"- {item['request']} {evidence}")
    return "\n".join(rows) + "\n"
