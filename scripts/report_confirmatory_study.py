"""Assemble the paper-ready summary from verified experiment receipts."""

import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path

from scipy.stats import binomtest

OUT = Path(__file__).resolve().parents[1] / "agent_outputs/confirmatory-20261209"


def r(p):
    return json.loads((OUT / p).read_text())


def pct(x, d=1):
    return f"{100 * x:.{d}f}"


def signed(x, d=2):
    return f"{100 * x:+.{d}f}"


def interval(v, d=2):
    return f"[{signed(v[0], d)}, {signed(v[1], d)}]"


def pv(p):
    return "<0.0001" if p < 1e-4 else f"{p:.4g}"


def line(name, c):
    return f"| {name} | {c['groups']} | {pct(c['left'], 2)}% / {pct(c['right'], 2)}% | {signed(c['delta'])} | {interval(c['simultaneous_ci'])} | {c['wins']} / {c['losses']} / {c['ties']} | {pv(c['holm_p'])} |"


def planner_diagnostics():
    summary = defaultdict(Counter)
    for filename, field in (("agent-trajectories.jsonl.gz", "steps"), ("online-trajectories.jsonl.gz", "reads")):
        with gzip.open(OUT / filename, "rt") as f:
            for line in f:
                run = json.loads(line)
                if run.get("scope", "external-test") != "external-test":
                    continue
                bucket = summary[run["arm"]]
                gaps = [" ".join(step["gap"].casefold().split()) for step in run[field]]
                bucket["trajectories"] += 1
                bucket["distinct_gap_sum"] += len(set(gaps))
                bucket["transitions"] += max(0, len(gaps) - 1)
                bucket["same_gap"] += sum(a == b for a, b in zip(gaps, gaps[1:]))
                bucket["all_gaps_identical"] += int(bool(gaps) and len(set(gaps)) == 1)
    return dict(summary)


def main():
    prim = r("primary-results.json")
    rr = r("retrieval-results.json")
    ag = r("agent-results.json")
    se = r("secondary-results.json")
    s = r("seed-stress-results.json")
    ft = r("fulltext-results.json")
    rep = r("replication-results.json")
    qt = r("quote-fix-results.json")
    gr = r("grader-repeat-results.json")
    repeated_fix = r("quote-repeat-results.json")
    online = r("online-results.json")
    bil = r("billing.json")
    ind = r("independent-verification.json")
    nav = r("navigation-audit.json")
    ret = rr["methods"]
    a1 = prim["A1"]
    f = ft["primary"]
    pol = online["test_effects"]
    graded = gr["agreement"]["grounded"]
    gm = gr["paired"]["majority"]
    corrected_majority = repeated_fix["paired"]["majority"]
    trained = online["test"]["wide-online"]
    initial = online["test"]["wide-initial"]
    dev = online["development"]
    by_read = online["source_found_by_read"]
    checkpoints = (1, 2, 4, 6, 8)
    read_rows = "\n".join(
        "| " + label + " | " + " | ".join(str(by_read[arm][i - 1]) for i in checkpoints) + " |"
        for arm, label in (("wide-initial", "Starting PPO"), ("wide-online", "Online PPO"))
    )
    cross = ind["sensitivity_excluding_all_questions_in_affected_groups"]
    qtot = sum(x["judgments"] for x in qt["conditions"].values())
    qwrap = sum(x["matched_after_delimiter_removal"] for x in qt["conditions"].values())
    qreleased = sum(x.get("new_released_claims", 0) for x in qt["conditions"].values())
    pairs = qt["conditions"]
    fixed = qt["posthoc_primary_contrast"]
    zero = pol["read_gold"]
    planning = planner_diagnostics()
    (OUT / "planning-audit.json").write_text(json.dumps(planning, indent=2) + "\n")
    planner = planning["wide-online"]
    benefit_upper = binomtest(zero["wins"], zero["groups"], alternative="less").proportion_ci(0.95).high
    rows = "\n".join(
        [
            line("Wide PPO / matched supervised · paper in first eight", prim["R1"]),
            line("Wide supervised / fused GraphSAGE · paper in first eight", prim["R2"]),
            line("Wide PPO + evidence-first / ranked + original · grounded answer", a1),
        ]
    )
    graph_names = {
        "ranked": "Screened ranked GraphSAGE",
        "wide-supervised": "Supervised / GraphSAGE",
        "wide-ppo": "PPO / GraphSAGE",
        "wide-text": "PPO / hybrid text",
        "wide-citation": "PPO / citations",
        "wide-walk": "PPO / DeepWalk",
        "wide-mlp": "PPO / MLP",
        "wide-gat": "PPO / GAT",
    }
    graph = "\n".join(
        f"| {label} | {x['read_gold']}/96 | {x['original']['grounded']}/96 | {x['repaired']['grounded']}/96 | {pct(x['repaired']['plausible'])}% |"
        for k, label in graph_names.items()
        for x in [se["methods"][k]]
    )
    repl = "\n".join(
        f"| {k.capitalize()} | {v['n']} | "
        + " | ".join(pct(v["methods"][m]["hit8"]) + "%" for m in ("fused", "ppo", "bm25", "reserve"))
        + " |"
        for k, v in rep["corpora"].items()
    )
    certainty = (
        "Its interval is inside the five-point practical margin."
        if min(zero["ci95"]) > -0.05 and max(zero["ci95"]) < 0.05
        else "The interval shows the remaining uncertainty against the five-point practical margin."
    )
    body = f"""# Research-agent results

Training a query–title ranker raised labeled-paper retrieval by **{signed(prim["R2"]["delta"])} percentage points** over fused GraphSAGE. PPO on a fixed slate added **{signed(prim["R1"]["delta"])} points** over the matched supervised checkpoint. Training PPO inside the adaptive reading loop changed source recovery by **{signed(zero["delta"])} points** on 236 fresh paired questions, 95% interval {interval(zero["ci95"])}.

![Registered effects and answer-grade sensitivity](../current/confirmatory-results.png)

## Registered comparisons

| Comparison and endpoint | Source groups | Rates | Difference, pp | Simultaneous 98.33% interval, pp | Wins / losses / ties | Holm p |
|---|---:|---:|---:|---:|---:|---:|
{rows}

The retrieval test used 524 LitSearch questions on a 64,183-paper graph with 371,514 in-corpus citations and 56,194 readable abstracts. Rankings use the original query once. The adaptive test gave both agents up to eight reads per question. The planner could change its search after each paper. A source-grounded pass required a released finding with a verified witness from a benchmark-labeled paper and at least 75% plausible reads. [Fixed protocol](protocol.json) · [Princeton LitSearch dataset](https://huggingface.co/datasets/princeton-nlp/LitSearch/tree/9573fb284a1026c998df47024b888a163f0f0e25)

We averaged seeds within questions, then questions within groups of overlapping labeled sources. The three primary effects use 20,000 paired bootstrap draws and Holm-adjusted paired randomization tests. Five points was the prespecified practically important gap. For fixed-slate PPO, only {prim["R1"]["wins"] + prim["R1"]["losses"]} of 476 source groups changed Hit@8. An exact one-sided 98.33% upper bound on the fraction that could change is {pct(prim["R1"]["disagreement_upper_98_33"], 2)}%, providing a conservative check on the narrow bootstrap interval. Across **15 independently trained head initializations**, the mean fixed-slate PPO increment was **{signed(s["mean_difference"])} points**, with a two-way seed-and-source 95% interval of {interval(s["two_way_ci95"])}. A second bootstrap grouped source components into 30 question-topic clusters. Its 95% interval for supervised over fused GraphSAGE was {interval(prim["R2"]["topic_sensitivity"]["ci95"])} points. [Seed results](seed-stress-results.json) · [Topic and subgroup checks](retrieval-results.json)

BM25 alone found a labeled source in the first eight for **{pct(ret["bm25"]["hit8"])}%** of source groups. The frozen fused pool reached **{pct(ret["fused-sage"]["hit50"])}%** at 50 candidates, limiting what its selectors could recover. The corpus includes 229 author-written questions and 295 questions generated from citation contexts. The human-authored subset gave BM25 {pct(rr["sensitivity"]["origin"]["manual"]["bm25"]["hit8"])}% and wide PPO {pct(rr["sensitivity"]["origin"]["manual"]["ppo"]["hit8"])}%. Eight test questions in two groups referenced titles present in previous validation data. Removing both groups gave {signed(cross["R2"]["delta"])} points for supervised over fused and {signed(cross["R1"]["delta"])} for PPO over supervised. [Independent verification](independent-verification.json) · [LitSearch paper](https://aclanthology.org/2024.emnlp-main.840/)

## Training PPO on actual reading decisions

Three seeds each completed six updates on 64 different native research queries per update. These **1,152 on-policy sessions** produced {online["train_reads"]:,} reading decisions. Each paper changed the next candidate set. The policy earned a scaled reward for fresh, relevant evidence and a one-time bonus for finding the labeled source. Both policies inherit the 34,208-query scientific-search pretraining and the same frozen graph and language models. Final checkpoints were fixed at update six.

| Held-out endpoint | Final online PPO | Starting PPO | Paired difference, pp | 95% interval, pp | Wins / losses / ties |
|---|---:|---:|---:|---:|---:|
| Labeled source opened | {trained["read_gold"]}/236 | {initial["read_gold"]}/236 | {signed(zero["delta"])} | {interval(zero["ci95"])} | {zero["wins"]} / {zero["losses"]} / {zero["ties"]} |
| Source-grounded answer, evidence-first writer | {trained["repaired"]["grounded"]}/236 | {initial["repaired"]["grounded"]}/236 | {signed(pol["grounded"]["delta"])} | {interval(pol["grounded"]["ci95"])} | {pol["grounded"]["wins"]} / {pol["grounded"]["losses"]} / {pol["grounded"]["ties"]} |

These 236 source groups had appeared in the one-shot retrieval diagnostic and had no previous adaptive run. The two policies chose different first papers on {online["changed_first_paper"]}/236 questions and different complete reading paths on {online["changed_paths"]}/236. The primary online source-recovery comparison gave p={pv(zero["p"])}. {certainty} As a conservative check for sparse disagreements, the positive population benefit cannot exceed the proportion of queries where training alone succeeds. Its one-sided exact 95% upper bound was {pct(benefit_upper, 2)} percentage points. [Online protocol](online-protocol.json) · [Training history](online-training.json) · [Paired test results](online-results.json)

The native development comparison used the same 64 questions at all three seeds. Source recovery averaged {pct(dev["left"])}% for the final policy and {pct(dev["right"])}% for the starting policy, paired difference {signed(dev["delta"])} points, 95% interval {interval(dev["ci95"])}. The external test assigned one seed to each question.

| External questions with a labeled source opened by read | 1 | 2 | 4 | 6 | 8 |
|---|---:|---:|---:|---:|---:|
{read_rows}

In the final policy's 236 test trajectories, {planner["same_gap"]:,} of {planner["transitions"]:,} consecutive searches ({pct(planner["same_gap"]/planner["transitions"])}%) used identical search text after case and whitespace normalization. The planner averaged {planner["distinct_gap_sum"]/planner["trajectories"]:.1f} distinct searches per trajectory. Candidate papers could still change as the agent opened papers and updated its graph anchors. The fixed-budget fallback also reuses the original question when the planner stops or successive reads yield no evidence. [Search repetition by agent](planning-audit.json)

![Sequential PPO training and held-out effects](../current/confirmatory-online-ppo.png)

## Graph and writer comparisons

On the first 240 questions, the ranked GraphSAGE agent opened a labeled paper on **{ag["ranked"]["read_gold"]}/240** and wide PPO on **{ag["wide-ppo"]["read_gold"]}/240**. Ranked selection saw an average {ag["ranked"]["offered_mean"]:.1f} screened titles per read. Wide PPO saw {ag["wide-ppo"]["offered_mean"]:.1f}. Many correctly opened papers never yielded a released answer.

| Candidate source and selector | Source opened | Original writer passed | Evidence-first writer passed | Plausible reads |
|---|---:|---:|---:|---:|
{graph}

All eight rows use the same 96 questions. The six additional arms change either the candidate source or the selector, while holding the planner, read budget and writer fixed. These secondary counts give limited precision for ranking graph architectures. The graph encoders use frozen native checkpoints. DeepWalk uses two length-20 walks per eligible start on the external graph. The primary and ablation collection recorded **{nav["reads"]:,} reads in {nav["trajectories"]:,} trajectories**. Every selected paper appeared on its shortlist and every evidence offset and hash verified. The corpus contained {nav["readable_without_title"]} readable records with empty titles, selected {nav["empty_title_read"]} times. [All graph results](../current/confirmatory-graph-surfaces.png) · [Trajectory review](TRAJECTORY-REVIEW.md)

**Grader audit.** On the HieRec question, the judge wrapped a correctly copied witness in quotation marks and the exact-match gate rejected it. Across {qtot:,} first-pass finding judgments, {qwrap:,} had an exact match after removing one matched pair of outer quotes. After all other QA, support and navigation gates, the correction released {qreleased} additional claims. Replaying the primary comparison gave **{pairs["wide-ppo/repaired"]["corrected_grounded"]}/240 versus {pairs["ranked/original"]["corrected_grounded"]}/240**, a paired difference of {signed(fixed["delta"])} points, 95% interval {interval(fixed["ci95"])}. The software fix preserves verbatim source checking. The table above retains the originally registered grades. [Correction protocol and implementation rule](quote-fix-protocol.json) · [Correction results](quote-fix-results.json)

Two fresh runs of the original grader on all 960 saved primary outputs produced unanimous binary source verdicts for {graded["unanimous"]}/960 and split verdicts for {graded["split"]}/960. Majority voting across all three grades gave {signed(gm["delta"])} points for the primary answer comparison, 95% interval {interval(gm["ci95"])}. Repeated grades use identical questions, read paths, claims and evidence. With the quotation fix applied to every grade, majority voting gave **{round(240 * corrected_majority["left"])}/240 versus {round(240 * corrected_majority["right"])}/240**, a difference of {signed(corrected_majority["delta"])} points, 95% interval {interval(corrected_majority["ci95"])}. The automated judge can accept adjacent evidence or withhold an answer to a publication-identification question even when the right paper was opened. [Original repeat grades](grader-repeat-results.json) · [Corrected repeat grades](quote-repeat-results.json)

## Independent checks on retrieval and reading

A second experiment used 364 previously unused scientific-search queries with clicked source papers. The alternating method takes the next unseen BM25 result, then the next unseen wide-PPO result. Its ordering was fixed before scoring these queries.

| Graph | Queries | Fused GraphSAGE | Wide PPO | BM25 | Alternating BM25 and PPO |
|---|---:|---:|---:|---:|---:|
{repl}

The alternating method led both panels. Its gain over PPO on the external graph survived correction for six paired tests (Holm p={pv(rep["contrasts"]["external reserve minus ppo"]["holm_p"])}). Its gain over PPO on the native graph had Holm p={pv(rep["contrasts"]["native reserve minus ppo"]["holm_p"])}. Clicked sources are incomplete relevance labels. [Replication design](replication-protocol.json) · [All six contrasts](replication-results.json)

On QASPER, the same extractive reader was given the correct paper and evaluated against human answers to **{f["queries"]:,} questions in {f["groups"]} papers**. Adding three question-ranked body paragraphs raised token F1 from **{pct(f["right"], 2)} to {pct(f["left"], 2)}** on a 0–100 scale, a paired gain of {signed(f["delta"])} points, 95% interval {interval(f["ci95"])}. This measures the reading stage in isolation. It covers textual answerable questions and excludes yes/no-only cases. [Human-answer results](fulltext-results.json) · [QASPER paper](https://aclanthology.org/2021.naacl-main.365/)

![Independent retrieval and reader checks](../current/confirmatory-robustness.png)

The study ran **3,064 adaptive sessions** in total, including 1,152 on-policy training sessions, 384 native development sessions and 1,528 external test sessions. The frozen benchmark measures finding and supporting evidence for specific questions. Novel scientific hypotheses, cross-disciplinary discovery, and open-ended answer completeness still require other evidence. Reported cloud compute for this study was **${bil["new_usd"]}**, or **${bil["combined_usd"]}** including the earlier runs. The final compute stopped {bil["minutes_until_compute_complete"]:.0f} minutes after study start. [Billing receipt](billing.json) · [Reproduction commands and checkpoints](REPRODUCE.md)
"""
    (OUT / "RESULTS.md").write_text(body)


if __name__ == "__main__":
    main()
