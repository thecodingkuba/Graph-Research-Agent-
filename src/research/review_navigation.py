"""Prospective reading decisions, assessed one title and search phrase at a time."""

from .language import object_schema


def assess_navigation(state, llm):
    def assess(text):
        return llm.call(
            "A researcher is exploring a literature query. Give the specific scientific topic of the "
            "candidate phrase. Would a researcher reasonably investigate this topic to learn about "
            "any part of the original query? Set plausible to true for the same problem, a named "
            "component or a concrete transferable method. A reading lead need only address one aspect, "
            "and can still be worth investigating before its outcome is known. Generic field overlap "
            "alone is insufficient. Judge the scientific topics in the two supplied strings.",
            {"research_query": state["query"], "candidate_topic": text},
            lambda o: {"topic": o["topic"], "plausible": o["plausible"]},
            90,
            schema=object_schema(
                topic={"type": "string", "minLength": 1, "maxLength": 160}, plausible={"type": "boolean"}
            ),
        )

    titles, gaps, decisions = [], [], []
    cache = {}
    for step in state["steps"]:
        for field in ("title", "gap"):
            value = step[field]
            if value not in cache:
                cache[value] = assess(value)
        title, gap = cache[step["title"]], cache[step["gap"]]
        if not title["plausible"]:
            titles.append(step["step"])
        if not gap["plausible"]:
            gaps.append(step["step"])
        decisions.append({"step": step["step"], "title": title, "search": gap})
    return {
        "unjustified_reads": titles,
        "drifting_searches": gaps,
        "decisions": decisions,
        "note": "Each topic was graded separately against the original question, before inspecting its abstract.",
    }
