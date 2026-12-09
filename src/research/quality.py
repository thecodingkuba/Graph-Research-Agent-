"""Development trajectory checks against the query and the archived source text."""

from hashlib import sha256
from pathlib import Path
from .language import object_schema
from .review_navigation import assess_navigation as navigation


def protocol_digest():
    """Fingerprint the policy, retrieval, language model interface and training loop."""
    base = Path(__file__).resolve().parent
    h = sha256()
    for path in [
        *(base / name for name in ("language.py", "lexical.py", "retrieval.py", "session.py", "policy.py")),
        base.parents[1] / "scripts" / "train_research_policy.py",
    ]:
        h.update(path.name.encode())
        h.update(path.read_bytes())
    return h.hexdigest()


def reviewer_digest():
    base = Path(__file__).resolve().parent
    return sha256(
        (base / "quality.py").read_bytes() + (base / "review_navigation.py").read_bytes()
    ).hexdigest()


def audit(state, corpus, llm, *, grade_reads=True):
    rows, errors = [], []
    seen = set()
    indexed = {e["evidence_id"]: e for e in state["evidence"]}
    if len(indexed) != len(state["evidence"]):
        errors.append("Duplicate evidence IDs in the bank")
    recorded = set()
    indices = {identifier: i for i, identifier in enumerate(corpus.ids)}
    for step in state["steps"]:
        paper = step["picked"]
        if paper in seen or paper not in {s["id"] for s in step["shortlist"]}:
            errors.append(f"Invalid selection at read {step['step']}")
        seen.add(paper)
        if paper not in indices:
            errors.append(f"Unknown corpus paper at read {step['step']}")
            continue
        abstract = corpus.abstracts[indices[paper]]
        if step["bank_size_before"] != len(recorded):
            errors.append(f"Invalid prior bank at read {step['step']}")
        for eid in step["evidence_ids"]:
            e = indexed.get(eid)
            if e is None:
                errors.append(f"Missing excerpt {eid} at read {step['step']}")
                continue
            if (
                not 0 <= e["start"] < e["end"] <= len(abstract)
                or eid in recorded
                or e["paper_id"] != paper
                or abstract[e["start"] : e["end"]] != e["excerpt"]
                or sha256(abstract.encode()).hexdigest() != e["abstract_sha256"]
            ):
                errors.append(f"Invalid provenance for excerpt {eid}")
            recorded.add(eid)
        if not grade_reads:
            continue

        def check(o):
            if type(o["investigates"]) != bool or type(o["transferable"]) != bool:
                raise ValueError("Invalid relevance assessment")
            grade = "direct" if o["investigates"] else "bridge" if o["transferable"] else "off-topic"
            return {"relevance": grade, "reason": o["topic"]}

        result = llm.call(
            "You are screening papers for a literature review. State the actual subject of this "
            "abstract in a short phrase. Set investigates=true when it studies, evaluates, or reviews a central "
            "mechanism in the question. A relevant paper can answer only part of the question. Set transferable=true "
            "if there is a concrete related technique worth examining. For a question about image compression, "
            "a review of image codecs investigates it, a speech codec using a transferable quantizer is a bridge, "
            "and a paper about compression garments is unrelated. Evaluate the paper's topic, not the completeness "
            "of a final answer. Use the two booleans independently.",
            {"question": state["query"], "paper_title": step["title"], "paper_abstract": abstract},
            check,
            150,
            schema=object_schema(
                topic={"type": "string", "minLength": 1, "maxLength": 200},
                investigates={"type": "boolean"},
                transferable={"type": "boolean"},
            ),
        )
        rows.append(
            {
                "paper": paper,
                "title": step["title"],
                "gap": step["gap"],
                "excerpts": len(step["evidence_ids"]),
                **result,
            }
        )
    if recorded != set(indexed):
        errors.append("Evidence is missing from the reading history")
    claims = []
    for claim in state.get("answer", {}).get("findings", []):
        if not claim["refs"] or any(i not in indexed for i in claim["refs"]):
            errors.append("Finding has an invalid citation")
            continue
        sources = [{"title": indexed[i]["title"], "excerpt": indexed[i]["excerpt"]} for i in claim["refs"]]
        verdict = llm.call(
            "Judge whether the cited excerpts support the empirical claim in its stated setting. "
            "Also judge whether it informs the question directly or via an identifiable bridge. "
            "Return supported, relevant and a short reason.",
            {"question": state["query"], "claim": claim["text"], "sources": sources},
            lambda o: {k: o[k] for k in ("supported", "relevant", "reason")},
            160,
            schema=object_schema(
                supported={"type": "boolean"},
                relevant={"type": "boolean"},
                reason={"type": "string", "minLength": 1, "maxLength": 320},
            ),
        )
        claims.append({"text": claim["text"], **verdict})
    proposals = []
    for item in state.get("answer", {}).get("hypotheses", []):
        text = item["text"].strip()
        if any(c in text for c in "{}") or text.casefold().rstrip("?.") == state[
            "query"
        ].strip().casefold().rstrip("?."):
            errors.append("Proposed experiment repeats the question or contains serialized model output")
            continue
        if not item["refs"] or any(i not in indexed for i in item["refs"]):
            errors.append("Proposed direction has an invalid citation")
            continue
        verdict = llm.call(
            "Assess the PROPOSED experiment. The result is allowed to be untested. Does an "
            "excerpt supply a recognizable basis for the proposed method or connection? "
            "Is the suggestion clearly tentative in its stated setting? Return a short "
            "description and two booleans.",
            {
                "question": state["query"],
                "proposal": item["text"],
                "sources": [indexed[i]["excerpt"] for i in item["refs"]],
            },
            lambda o: {k: o[k] for k in ("basis", "motivated", "tentative")},
            130,
            schema=object_schema(
                basis={"type": "string", "minLength": 1, "maxLength": 250},
                motivated={"type": "boolean"},
                tentative={"type": "boolean"},
            ),
        )
        proposals.append({"text": item["text"], **verdict})
    return {"reads": rows, "claims": claims, "proposals": proposals, "integrity_errors": errors}


def problems(state, report, route):
    n = len(state["steps"])
    issues = list(report["integrity_errors"])
    if any(not c["supported"] or not c["relevant"] for c in report["claims"]):
        issues.append("A finding failed the support or question-relevance check")
    if any(not c["motivated"] or not c["tentative"] for c in report.get("proposals", [])):
        issues.append("A proposed direction lacks a source-backed motivation or overstates its status")
    if len(route["unjustified_reads"]) > n // 4:
        issues.append("More than a quarter of selected titles lack a plausible connection")
    if len(route["drifting_searches"]) > n // 4:
        issues.append("More than a quarter of searches drifted from the original question")
    off_topic = sum(r["relevance"] == "off-topic" for r in report["reads"])
    if report["reads"] and n >= 4 and off_topic > n / 2:
        issues.append("Most inspected abstracts supplied no direct or transferable connection")
    answer = state.get("answer", {})
    if not answer.get("findings") and not answer.get("limitations"):
        issues.append("Empty answer has no explicit evidence gap")
    if n >= 4 and not state.get("evidence"):
        issues.append("Four or more reads produced no verifiable evidence")
    if n == 0:
        issues.append("No paper inspected")
    return issues


def review_and_retry(state, corpus, llm, directory, policy=None):
    """Keep the original result and re-run the same question under explicit recovery policies."""
    import json
    from .session import render, run_session, save_json

    directory.mkdir(parents=True, exist_ok=True)
    record = []
    inspected = []
    attempts = [("original", policy, False), ("focused", policy, True)]
    if policy is not None:
        attempts.append(("ranked-recovery", None, True))
    for name, selector, strict in attempts:
        dst = directory / name
        dst.mkdir(exist_ok=True)
        if strict:
            trace = dst / "trace.json"
            recovered = json.loads(trace.read_text()) if trace.exists() else {}
            if "answer" not in recovered:
                recovered, _ = run_session(
                    corpus,
                    llm,
                    state["query"],
                    state["method"],
                    state["read_budget"],
                    policy=selector,
                    seed=state["seed"],
                    fixed_budget=True,
                    focused_retry=True,
                    output=dst,
                )
        else:
            recovered = state
        receipt = dst / "assessment.json"
        if (
            receipt.is_file()
            and json.loads(receipt.read_text()).get("reviewer_sha256") == reviewer_digest()
        ):
            assessment = json.loads(receipt.read_text())
        else:
            assessed = audit(recovered, corpus, llm)
            route = navigation(recovered, llm)
            assessment = {
                "reviewer_sha256": reviewer_digest(),
                "source_audit": assessed,
                "navigation": route,
                "issues": problems(recovered, assessed, route),
            }
            save_json(receipt, assessment)
        record.append(
            {
                "attempt": name,
                "reads": len(recovered["steps"]),
                "findings": len(recovered["answer"]["findings"]),
                "issues": assessment["issues"],
            }
        )
        inspected.append((name, recovered, assessment))
        if not assessment["issues"]:
            break
    if record[-1]["issues"]:
        # A failed proposed experiment must not erase sound findings. Keep every raw
        # attempt, and offer a narrower brief only when its original reading path passes.
        for name, source, assessment in reversed(inspected):
            checks = assessment["source_audit"]
            valid = {c["text"] for c in checks["claims"] if c["supported"] and c["relevant"]}
            findings = [c for c in source["answer"]["findings"] if c["text"] in valid]
            if not findings or not source["answer"].get("hypotheses"):
                continue
            answer = {**source["answer"], "findings": findings, "hypotheses": []}
            revised = {**source, "answer": answer, "revised_from": name}
            checked = {
                **checks,
                "claims": [c for c in checks["claims"] if c["text"] in valid],
                "proposals": [],
            }
            issues = problems(revised, checked, assessment["navigation"])
            if issues:
                continue
            saved = name + "-evidence-only"
            dst = directory / saved
            dst.mkdir(exist_ok=True)
            revised["quality_status"] = "reviewed evidence only"
            save_json(dst / "trace.json", revised)
            (dst / "brief.md").write_text(render(source["query"], answer, source["evidence"]))
            save_json(
                dst / "assessment.json",
                {
                    "reviewer_sha256": reviewer_digest(),
                    "source_audit": checked,
                    "navigation": assessment["navigation"],
                    "issues": [],
                    "source_attempt": name,
                    "withheld": source["answer"]["hypotheses"],
                },
            )
            record.append(
                {
                    "attempt": saved,
                    "reads": len(revised["steps"]),
                    "additional_reads": 0,
                    "findings": len(findings),
                    "issues": [],
                }
            )
            break
    result = {
        "status": "passed" if not record[-1]["issues"] else "needs diagnosis",
        "attempts": record,
        "selected": None if record[-1]["issues"] else record[-1]["attempt"],
    }
    save_json(directory / "review.json", result)
    return result
