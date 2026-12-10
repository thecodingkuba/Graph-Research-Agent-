"""Grade a fixed raw trajectory and produce a source-qualified version of its brief."""

import re

from .language import object_schema
from .quality import audit, navigation


def canonical_witness(witness, sources):
    """Strip one matched formatting quote only if the enclosed text occurs verbatim."""
    if any(witness in s["excerpt"] for s in sources):
        return witness
    pairs = {'"': '"', "'": "'", "“": "”", "‘": "’"}
    if len(witness) >= 2 and pairs.get(witness[0]) == witness[-1]:
        inner = witness[1:-1]
        if any(inner in s["excerpt"] for s in sources):
            return inner
    return witness


def direct_finding(query, finding, evidence, llm, extractor, *, allow_quoted_witness=True):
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
    return verify_verdict(query, verdict, sources, llm, extractor, allow_quoted_witness=allow_quoted_witness)


def verify_verdict(query, verdict, sources, llm, extractor, *, allow_quoted_witness=True):
    raw_witness = verdict["witness"]
    witness = canonical_witness(raw_witness, sources) if allow_quoted_witness else raw_witness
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
        "witness": witness,
        **({"raw_witness": raw_witness} if witness != raw_witness else {}),
        "source_judge_direct": verdict["direct"],
        "direct": any(c["responds"] for c in checks),
        "witness_verified": matched,
        "extractive_checks": checks,
    }


def assess(state, corpus, llm, extractor, *, allow_quoted_witness=True):
    report = audit(state, corpus, llm, grade_reads=False)
    route = navigation(state, llm)
    evidence = {e["evidence_id"]: e for e in state["evidence"]}
    supported = {c["text"] for c in report["claims"] if c["supported"] and c["relevant"]}
    grades = [
        dict(text=f["text"], refs=f["refs"], **direct_finding(state["query"], f, evidence, llm, extractor, allow_quoted_witness=allow_quoted_witness))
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
