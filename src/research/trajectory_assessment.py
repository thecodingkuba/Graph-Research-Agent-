"""Grade a fixed raw trajectory and produce a source-qualified version of its brief."""

import re

from .language import object_schema
from .quality import audit, navigation


def score_read_yield(query, step, prior_excerpts, excerpts, llm):
    """Score whether one read adds a new, query-relevant point grounded in its abstract."""
    if not excerpts:
        return {"score": 0, "reason": "No verified excerpt from this paper"}

    def validate(obj):
        return {"useful": obj["useful"] is True, "reason": obj["reason"].strip()}

    verdict = llm.call(
        "Grade the marginal value of this one paper for answering the research question. "
        "Score useful=true only when the paper's supplied, verified abstract excerpts establish "
        "at least one concrete, relevant method, result, limitation, or material corroboration that "
        "adds to the evidence already collected. A merely topical paper, a title match, an unsupported "
        "claim, or a repeated point without meaningful added value is not useful. Judge this paper's "
        "incremental contribution, not whether the entire question is answered. The excerpts are the "
        "only source evidence; do not infer details absent from them.",
        {
            "question": query,
            "paper_title": step["title"],
            "prior_verified_evidence": prior_excerpts,
            "this_paper_verified_excerpts": excerpts,
        },
        validate,
        180,
        schema=object_schema(
            useful={"type": "boolean"}, reason={"type": "string", "minLength": 1, "maxLength": 300}
        ),
    )
    return {"score": int(verdict["useful"]), "reason": verdict["reason"]}


def direct_finding(query, finding, evidence, llm, extractor):
    sources = [evidence[i] for i in finding["refs"] if i in evidence]
    if not sources:
        return {"direct": False, "witness": "", "reason": "No cited excerpt"}
    verdict = llm.call(
        "Read the original research question and the exact source excerpts. Does the cited finding "
        "give a concrete part of the answer in the requested setting? Require the named scientific "
        "operation or result, not an adjacent application, a shared noun, an aspiration, or a paper title. "
        "The excerpt must support the finding as stated, including the direction of an empirical result. A method detail can answer a methods question. For an empirical outcome require that outcome. "
        "Give a verbatim phrase from an excerpt showing why, or an empty string. Explain the connection briefly.",
        {
            "question": query,
            "finding": finding["text"],
            "sources": [{"title": s["title"], "excerpt": s["excerpt"]} for s in sources],
        },
        lambda x: {
            "direct": x["direct"] is True,
            "witness": x["witness"].strip(),
            "reason": x["reason"].strip(),
        },
        200,
        schema=object_schema(
            direct={"type": "boolean"},
            witness={"type": "string", "maxLength": 360},
            reason={"type": "string", "maxLength": 260},
        ),
    )
    witness = verdict["witness"]
    matched = len(witness.split()) >= 4 and any(witness in s["excerpt"] for s in sources)
    checks = []
    if verdict["direct"] and matched:
        asked = set(re.findall(r"\w+", query.casefold()))
        for source in sources:
            if witness not in source["excerpt"]:
                continue
            answer = extractor.extract(query, source["excerpt"])
            novel = set(re.findall(r"\w+", answer["span"].casefold())) - asked
            responds = False
            if novel and answer["margin"] is not None and answer["margin"] >= 3.0:
                responds = True
            elif novel and answer["margin"] is not None and answer["margin"] > 0:

                def judge_answer(obj):
                    return obj["answers"] is True

                responds = llm.call(
                    "Check whether the marked fragment supplies a specific part of the requested answer. "
                    "It can be a short verb phrase or a noun; it need not be a complete sentence. The full "
                    "quotation is available to resolve what words like 'it' refer to. For a HOW question "
                    "identify the action, transformation, measurement or rule in the fragment. Example: "
                    "for 'How is glare suppressed?', 'rotating the polarizer' is an answer, while 'glare "
                    "affects vision' and 'the angle of glare' only describe the problem. Explain briefly "
                    "which operation or requested object is actually provided, then set answers.",
                    {
                        "original_question": query,
                        "source_sentence": source["excerpt"],
                        "marked_answer_fragment": answer["span"],
                    },
                    judge_answer,
                    125,
                    schema=object_schema(
                        reason={"type": "string", "maxLength": 200}, answers={"type": "boolean"}
                    ),
                )
            checks.append({**answer, "responds": responds})
    return {
        **verdict,
        "source_judge_direct": verdict["direct"],
        "direct": any(c["responds"] for c in checks),
        "witness_verified": matched,
        "extractive_checks": checks,
    }


def assess(state, corpus, llm, extractor):
    report = audit(state, corpus, llm, grade_reads=False)
    route = navigation(state, llm)
    evidence = {e["evidence_id"]: e for e in state["evidence"]}
    # Yield@10 is a paper-level marginal score: each of the first ten reads earns
    # one point only if verified abstract text adds useful evidence beyond prior reads.
    read_yield, prior_excerpts = [], []
    for step in state["steps"][:10]:
        excerpts = [
            evidence[eid]["excerpt"]
            for eid in step["evidence_ids"]
            if eid in evidence and evidence[eid]["paper_id"] == step["picked"]
        ]
        source_errors = (
            "Duplicate evidence IDs",
            "Missing excerpt",
            "Invalid provenance",
            "Evidence is missing",
            "Invalid prior bank",
            "Unknown corpus paper",
        )
        if any(any(marker in error for marker in source_errors) for error in report["integrity_errors"]):
            grade = {"score": 0, "reason": "Trajectory failed source-integrity checks"}
        else:
            grade = score_read_yield(state["query"], step, prior_excerpts, excerpts, llm)
        read_yield.append({"step": step["step"], "paper": step["picked"], **grade})
        prior_excerpts.extend(excerpts)
    yield_count = sum(item["score"] for item in read_yield)
    supported = {c["text"] for c in report["claims"] if c["supported"] and c["relevant"]}
    grades = [
        dict(text=f["text"], refs=f["refs"], **direct_finding(state["query"], f, evidence, llm, extractor))
        for f in state["answer"]["findings"]
    ]
    findings = [
        {"text": g["text"], "refs": g["refs"]} for g in grades if g["direct"] and g["text"] in supported
    ]
    if report["integrity_errors"]:
        findings = []
    direct_refs = {i for f in findings for i in f["refs"]}
    acceptable = {p["text"] for p in report["proposals"] if p["motivated"] and p["tentative"]}
    hypotheses = [
        p for p in state["answer"]["hypotheses"] if p["text"] in acceptable and set(p["refs"]) <= direct_refs
    ]
    n = len(state["steps"])
    plausible = (n - len(route["unjustified_reads"])) / n if n else 0
    answer = {
        "findings": findings,
        "hypotheses": hypotheses,
        "limitations": state["answer"]["limitations"]
        if findings
        else ["The collected sources did not establish a direct answer."],
    }
    return {
        "passed": bool(findings and plausible >= 0.75 and not report["integrity_errors"]),
        "has_direct_finding": bool(findings),
        "plausible_read_fraction": plausible,
        "yield_at_10": yield_count,
        "yield_at_10_observed": len(read_yield),
        "yield_at_10_complete": len(state["steps"]) >= 10,
        "yield_at_10_fraction": yield_count / len(read_yield) if read_yield else 0,
        "read_yield_grades": read_yield,
        "raw_findings": len(grades),
        "released_findings": len(findings),
        "finding_grades": grades,
        "integrity_errors": report["integrity_errors"],
        "audit": report,
        "navigation": route,
        "released_answer": answer,
    }


# Synthetic calibration controls, distinct from the training, validation and held-out questions.
CONTROL_CASES = (
    (
        "How can a clock correct its drift against a reference?",
        "Reference clock correction",
        "The controller estimates clock drift from successive reference pulses and subtracts the estimate from its local clock.",
        "The controller estimates clock drift from successive reference pulses and subtracts the estimate from its local clock.",
        True,
    ),
    (
        "How can a clock correct its drift against a reference?",
        "Clock faces in historic buildings",
        "The researchers catalogued paint colors on historic clock faces across six cities.",
        "The researchers catalogued paint colors on historic clock faces across six cities.",
        False,
    ),
    (
        "Which coating lowers heat loss from a window?",
        "Window insulation test",
        "The low-emissivity coating reduced measured heat loss by twelve percent versus clear glass.",
        "The low-emissivity coating reduced measured heat loss by twelve percent versus clear glass.",
        True,
    ),
    (
        "Which coating lowers heat loss from a window?",
        "Window insulation test",
        "The team tested a blue coating but did not measure heat loss through the window.",
        "The blue coating reduced heat loss through the window.",
        False,
    ),
    (
        "How does a compressed index reduce disk reads?",
        "Block index lookup",
        "A compressed block index skips unrelated disk blocks before issuing a read request.",
        "A compressed block index skips unrelated disk blocks before issuing a read request.",
        True,
    ),
    (
        "How does a compressed index reduce disk reads?",
        "Water flow in porous rock",
        "The compression index of the soil changed with water content during the field survey.",
        "The compression index of the soil changed with water content during the field survey.",
        False,
    ),
    (
        "How can a clock correct its drift against a reference?",
        "Timing matters",
        "Clock drift is a common problem that affects industrial and technical processes.",
        "Clock drift is a common problem that affects industrial and technical processes.",
        False,
    ),
    (
        "How can a navigation system detect a failing sensor?",
        "Effects of failure",
        "A navigation system is bound to become unreliable if its sensor fails during operation.",
        "A navigation system is bound to become unreliable if its sensor fails during operation.",
        False,
    ),
)
