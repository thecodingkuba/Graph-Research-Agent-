"""Verify and summarize the paired live reading comparison, including review packets."""

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import random

import numpy as np
from run_embedding_context import OUT, MANIFEST, BUDGETS
from score_research import interval
from src.research.embedding_context import ARMS, METHODS
from src.research.session import render, save_json
from train_research_policy import questions


def read(p):
    return json.loads(p.read_text())


def gather(root):
    tests = [q for q in questions(MANIFEST) if q["split"] == "test"]
    rows, packets, keys = [], [], []
    for arm in (*ARMS, "deployed-ppo", "deployed-ranked"):
        for qi,q in enumerate(tests):
            d = root/"test"/arm/f"q{qi:02d}"
            if not (d/"done.json").is_file():
                continue
            receipt = read(d/"done.json")
            trace_path = d/"trace.json"
            if hashlib.sha256(trace_path.read_bytes()).hexdigest() != receipt["trace_sha256"]:
                raise ValueError(f"Changed trace {d}")
            state = read(trace_path)
            if state["query"] != q["query"] or state["corpus_size"] != 50000 or state["training"]:
                raise ValueError(f"Incorrect session identity {d}")
            picks = [s["picked"] for s in state["steps"]]
            if len(set(picks)) != len(picks) or len(picks)>max(BUDGETS):
                raise ValueError(f"Repeated read or exceeded budget {d}")
            for budget in BUDGETS:
                rep = read(d/f"assessment-{budget}.json")
                steps = state["steps"][:budget]
                # The native audit rechecks every raw excerpt at its source offsets and verifies citations.
                if rep["actual_reads"] != len(steps):
                    raise ValueError(f"Prefix mismatch {d}")
                options, overrides, forced, strict_overrides = 0,0,0,0
                for s in steps:
                    choice = s.get("embedding_decision")
                    if choice:
                        if choice["selected"]!=s["picked"] or set(choice["presented_order"])!={p["id"] for p in s["shortlist"]}:
                            raise ValueError(f"Decision/observed shortlist mismatch {d}")
                        if choice["embedding_top"] is not None and len(choice["candidates"])>1:
                            options+=1
                            overrides+=choice["selected"]!=choice["embedding_top"]
                            method = choice["embedding_method"]
                            candidates = {c["paper"]:c for c in choice["candidates"]}
                            selected, top = candidates[choice["selected"]], candidates[choice["embedding_top"]]
                            if method == "joint":
                                spaces = ("scibert","mlp","sage","gat","deepwalk")
                                strict_overrides += sum(selected[m]["rank"] for m in spaces) > sum(top[m]["rank"] for m in spaces)
                            else:
                                u, v = selected[method]["cosine"], top[method]["cosine"]
                                strict_overrides += v is not None and (u is None or u < v)
                        if len(choice["candidates"])==1: forced+=1
                        if arm.startswith("copy-") and choice["selected"]!=choice["embedding_top"]:
                            raise ValueError(f"Copy control did not execute advisor choice {d}")
                    elif len(s["shortlist"])>1:
                        options+=1
                        overrides+=s["selection"]["shortlist_rank"]!=1
                    else:
                        forced+=1
                claims=rep["audit"]["claims"]
                rows.append(dict(arm=arm,question=qi,family=q["family"],budget=budget,
                         actual_reads=len(steps),passed=int(rep["passed"]),direct=int(rep["has_direct_finding"]),
                         plausible=rep["plausible_read_fraction"],facets=float(np.mean(rep["facet_grades"])),
                         graded_claims=len(claims),supported_claims=sum(bool(c["supported"]) for c in claims),
                         integrity_issues=len(rep["integrity_errors"]),alternatives=options,overrides=overrides,
                         forced=forced,strict_overrides=strict_overrides,raw_excerpt_count=sum(len(s["evidence_ids"]) for s in steps)))
                evidence_ids={eid for step in steps for eid in step["evidence_ids"]}
                evidence=[e for e in state["evidence"] if e["evidence_id"] in evidence_ids]
                answer=rep["released_answer"]
                packets.append({"query":q["query"],"facets":q["facets"],"brief":render(q["query"],answer,evidence),
                       "grades":[None]*len(q["facets"]), "claim_review":[{"claim":c["text"],
                       "cited_evidence":c["refs"],"supported":None} for c in answer["findings"]],
                       "constraint_review":[{"constraint":c,"violated":None} for c in q.get("constraints",[])]})
                keys.append(dict(arm=arm,query_index=qi,family=q["family"],budget=budget,actual_reads=len(steps)))
    return rows,packets,keys


def macro(entries,metric):
    fam=defaultdict(list)
    for r in entries:
        fam[r["family"]].append(r[metric])
    return {f:float(np.mean(v)) for f,v in fam.items()}


def write_matched_progress(root, groups, summary):
    """Show scores only for questions already completed by every main arm."""
    final_budget = max(BUDGETS)
    by_arm = {
        arm: {row["question"]: row for row in groups[arm, final_budget]}
        for arm in ARMS
    }
    common = set.intersection(*(set(rows) for rows in by_arm.values()))
    families = {by_arm["titles"][q]["family"] for q in common}
    total = len(common)
    lines = [
        "# Matched research answers",
        "",
        f"{summary['sessions']}/{summary['expected_sessions']} trajectories have completed all four assessments. "
        f"All 13 main arms have completed the same {total}/20 questions across {len(families)}/10 families.",
        "",
        f"Each entry counts answers that passed the frozen automated checks at {final_budget} reads. "
        "The same questions contribute to every row.",
        "",
        "| Embedding advice | Agent uses advice | Agent follows top choice |",
        "|---|---:|---:|",
    ]
    names = {"scibert":"SciBERT", "mlp":"MLP", "sage":"GraphSAGE",
             "gat":"GAT", "deepwalk":"DeepWalk", "joint":"All five"}
    def passes(arm):
        return sum(by_arm[arm][q]["passed"] for q in common)
    for method in METHODS:
        lines.append(f"| {names[method]} | {passes('context-'+method)}/{total} | "
                     f"{passes('copy-'+method)}/{total} |")
    lines.extend([
        "",
        f"The titles-only selector passed {passes('titles')}/{total} on these questions. "
        "The report updates as all arms finish additional questions.",
        "",
        "[Trajectory counts](STATUS.md) · [Shared-state next-read results](shared-states/RESULTS.md) · "
        "[Experiment protocol](protocol.json)",
    ])
    if summary["complete"]:
        lines.extend(["", "[Final results and paired uncertainty](RESULTS.md)"])
    pending = root / "MATCHED.tmp"
    pending.write_text("\n".join(lines) + "\n")
    pending.replace(root / "MATCHED.md")


def summarize(root, partial=False):
    rows,packets,keys=gather(root)
    tests=[q for q in questions(MANIFEST) if q["split"]=="test"]
    expected=(len(ARMS)+2)*len(tests)*len(BUDGETS)
    if len(rows)!=expected and not partial:
        raise RuntimeError(f"Incomplete harness: {len(rows)}/{expected} prefix assessments")
    groups=defaultdict(list)
    for row in rows:
        groups[row["arm"],row["budget"]].append(row)
    agg=[]
    for (arm,b),items in sorted(groups.items()):
        num=sum(r["alternatives"] for r in items)
        claims=sum(r["graded_claims"] for r in items)
        agg.append(dict(arm=arm,budget=b,sessions=len(items),families=len(macro(items,"passed")),passed=sum(r["passed"] for r in items),
            pass_rate=float(np.mean(list(macro(items,'passed').values()))),direct=sum(r["direct"] for r in items),
            facet_coverage=float(np.mean(list(macro(items,"facets").values()))),plausible=float(np.mean(list(macro(items,"plausible").values()))),
            read_total=sum(r["actual_reads"] for r in items),with_alternatives=num,
            overrides=sum(r["overrides"] for r in items),strict_overrides_at_logged_precision=sum(r["strict_overrides"] for r in items),override_rate=sum(r["overrides"] for r in items)/num if num else None,
            supported_claim_fraction=sum(r["supported_claims"] for r in items)/claims if claims else None,
            integrity_issues=sum(r["integrity_issues"] for r in items)))
    paired=[]
    pairs=[(f"context-{m}",f"copy-{m}") for m in METHODS]+[(f"context-{m}","titles") for m in METHODS]+[("deployed-ppo","deployed-ranked")]
    for b in BUDGETS:
        for arm,ref in pairs:
            a={r["question"]:r for r in groups[arm,b]};c={r["question"]:r for r in groups[ref,b]}
            common=sorted(a.keys() & c.keys())
            if not common: continue
            for metric in ("passed","facets","plausible"):
                differences=macro([dict(family=a[i]["family"],delta=a[i][metric]-c[i][metric]) for i in common],"delta")
                vals=list(differences.values())
                paired.append(dict(budget=b,arm=arm,reference=ref,metric=metric,questions=len(common),families=len(vals),
                             delta=float(np.mean(vals)),ci95=interval(vals,np.random.default_rng(20261209))))
    summary={"complete":len(rows)==expected,"sessions":len(rows)//len(BUDGETS),"expected_sessions":expected//len(BUDGETS),
             "aggregates":agg,"paired":paired}
    save_json(root/"progress.json",summary)
    write_matched_progress(root, groups, summary)
    if partial:
        return summary
    save_json(root/"comparison.json",summary)
    save_json(root/"by-question.json",rows)
    ordering=list(range(len(packets))); random.Random(20261209).shuffle(ordering)
    save_json(root/"review.json",[dict(id=f"brief-{n:05d}",**packets[i]) for n,i in enumerate(ordering)])
    save_json(root/"review-key.json",[dict(id=f"brief-{n:05d}",**keys[i]) for n,i in enumerate(ordering)])
    ag={r["arm"]:r for r in agg if r["budget"]==20}
    markdown=["# Embedding advice in a budgeted literature search","",
      f"All {summary['sessions']} held-out trajectories finished. Each experimental arm saw the same 20 questions across ten families and the same cap of 20 abstract reads. Full session outputs are graded separately at 5, 10, 15 and 20 reads. Grades below are automated.","",
      "| Embedding or control | Agent passes | Copy passes | Agent overrides with a choice | Agent facet coverage | Paired pass difference, 95% family bootstrap |",
      "|---|---:|---:|---:|---:|---:|"]
    for m in METHODS:
        a,c=ag["context-"+m],ag["copy-"+m]
        f=next(r for r in paired if r["budget"]==20 and r["arm"]=="context-"+m and r["reference"]=="copy-"+m and r["metric"]=="passed")
        markdown.append(f"| {m} | {a['passed']}/20 | {c['passed']}/20 | {a['overrides']}/{a['with_alternatives']} | {a['facet_coverage']:.1%} | {100*f['delta']:+.1f} pp [{100*f['ci95'][0]:+.1f}, {100*f['ci95'][1]:+.1f}] |")
    markdown+=["",f"The titles-only agent passed {ag['titles']['passed']}/20. In the separate standard GraphSAGE pipeline, the deployed raw-vector PPO checkpoint passed {ag['deployed-ppo']['passed']}/20 and first-screened selection passed {ag['deployed-ranked']['passed']}/20. The pilot PPO checkpoint was selected after nine training decisions.","",
       "All five spaces use the same 50,000 globally indexed papers. All contextual arms use the same keyword, semantic and direct-citation candidate generator, Qwen title screen, gap planner, reader, writer and source checks. The contextual choice sees hash-ordered titles, the question, current gap, previous evidence, remaining reads and embedding-based signals. Copy chooses the top embedding recommendation in its current feasible slate. The joint control adds within-slate ranks with equal weights. Each arm follows its own subsequent reading history. The titles-only control removes the advice at decision time. The shared candidate generator still uses SciBERT.","",
       "A pass requires a direct source-supported finding, intact provenance, and at least 75% plausible reads. Scores use first attempts. Every saved excerpt is checked against its abstract text, character offsets and source hash. The independent resampling units are ten question families. This established test set has been used in prior experiments. Automated facet grades use released findings. The blinded packet is available for independent human scoring.","",
       "[All prefix results](comparison.json) · [Per-question outcomes](by-question.json) · [Blinded briefs](review.json) · [Protocol](protocol.json) · [Reading traces](test/)", "", "The shared-state comparison applies all selectors before reads one and six on the same 20 saved ranked trajectories and grades the abstracts available on those slates. [Shared-state results](shared-states/results.json) · [Blinded next-read packet](shared-states/next-read-review.json)"]
    counts = {(entry["arm"], entry["budget"]): entry["passed"] for entry in agg}
    markdown.extend([
        "", "## What the reading budget buys", "",
        "Each column counts passing briefs out of the same 20 questions. "
        "The four briefs for a question come from successive stages of one reading session. "
        "A later brief can lose a finding or include more implausible reads, so counts can decrease.", "",
        "| Selection method | " + " | ".join(f"{b} reads" for b in BUDGETS) + " |",
        "|---|" + "---:|" * len(BUDGETS),
    ])
    labels = {"scibert": "SciBERT", "mlp": "MLP", "sage": "GraphSAGE",
              "gat": "GAT", "deepwalk": "DeepWalk", "joint": "All five"}
    arms = [(prefix + method, f"{label}, {action}")
            for method, label in labels.items()
            for prefix, action in (("context-", "agent uses advice"), ("copy-", "follows top choice"))]
    arms.extend([("titles", "Titles only"), ("deployed-ppo", "Deployed PPO"),
                 ("deployed-ranked", "Deployed first-screened")])
    for arm, label in arms:
        markdown.append(f"| {label} | " + " | ".join(str(counts[arm, b]) for b in BUDGETS) + " |")
    markdown.extend([
        "", "## From a question to a cited answer", "",
        "The planner identifies an unresolved part of the question. Retrieval combines keyword matches, "
        "SciBERT text similarity and citations to papers already serving as anchors. A shared title screen "
        "retains up to four direct candidates, or up to two bridge candidates when it finds no direct match. "
        "Each abstract opened costs one read. The decision model sees candidate titles in a stable order "
        "independent of their embedding ranks.", "",
        "SciBERT compares the gap text with each candidate paper. The learned MLP, GraphSAGE, GAT and DeepWalk "
        "compare each candidate with the closest eligible anchor in their respective embedding spaces. "
        "Each supplies a rank, cosine similarity, closest anchor title and available similarity to past reads. "
        "The agent interprets these signals alongside its current evidence and remaining budget, then returns "
        "one paper ID. The reader opens that abstract, records source-verifiable excerpts and passes those "
        "excerpts to the next planning step. A different choice can therefore change every later candidate set.", "",
        "On a saved clustering question the text and MLP rankings favoured RNN-DBSCAN, while the three other "
        "rankings favoured a paper on electrostatic forces. Following the combined ranks selected the latter. "
        "The agent chose RNN-DBSCAN. [Decision before the sixth abstract](shared-states/q14-before-06.json)", "",
        "One shared-state grading error illustrates the limit of automated relevance scoring. For a question "
        "about community detection in graphs, the grader accepted a fragment about normalising simulations. "
        "The fragment does not identify a community-detection objective or scale parameter. Human adjudication "
        "is outstanding. [Accepted excerpt and question](shared-states/q03-before-01.json)", "",
        "[Reading-loop diagram](../current/research-reading-loop.png) · "
        "[Detailed model and retrieval methods](../technical-reference.md)",
    ])
    from plot_embedding_context import plot
    plot(root)
    markdown.insert(4, "![Held-out comparison and paired uncertainty](results.png)\n")
    (root/"RESULTS.md").write_text("\n".join(markdown)+"\n")
    return summary


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--partial",action="store_true")
    args=p.parse_args()
    result=summarize(OUT,args.partial)
    print(f"{result['sessions']}/{result['expected_sessions']} complete")
