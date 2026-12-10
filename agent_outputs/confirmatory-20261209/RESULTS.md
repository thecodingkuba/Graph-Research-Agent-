# Research-agent results

Training a query–title ranker raised labeled-paper retrieval by **+23.39 percentage points** over fused GraphSAGE. PPO on a fixed slate added **+0.07 points** over the matched supervised checkpoint. Training PPO inside the adaptive reading loop changed source recovery by **-1.27 points** on 236 fresh paired questions, 95% interval [-3.81, +1.27].

![Registered effects and answer-grade sensitivity](../current/confirmatory-results.png)

## Registered comparisons

| Comparison and endpoint | Source groups | Rates | Difference, pp | Simultaneous 98.33% interval, pp | Wins / losses / ties | Holm p |
|---|---:|---:|---:|---:|---:|---:|
| Wide PPO / matched supervised · paper in first eight | 476 | 45.97% / 45.90% | +0.07 | [-0.28, +0.49] | 3 / 2 / 471 | 1 |
| Wide supervised / fused GraphSAGE · paper in first eight | 476 | 45.90% / 22.50% | +23.39 | [+18.14, +28.58] | 127 / 15 / 334 | <0.0001 |
| Wide PPO + evidence-first / ranked + original · grounded answer | 240 | 6.25% / 4.17% | +2.08 | [-0.83, +5.00] | 7 / 2 / 231 | 0.3594 |

The retrieval test used 524 LitSearch questions on a 64,183-paper graph with 371,514 in-corpus citations and 56,194 readable abstracts. Rankings use the original query once. The adaptive test gave both agents up to eight reads per question. The planner could change its search after each paper. A source-grounded pass required a released finding with a verified witness from a benchmark-labeled paper and at least 75% plausible reads. [Fixed protocol](protocol.json) · [Princeton LitSearch dataset](https://huggingface.co/datasets/princeton-nlp/LitSearch/tree/9573fb284a1026c998df47024b888a163f0f0e25)

We averaged seeds within questions, then questions within groups of overlapping labeled sources. The three primary effects use 20,000 paired bootstrap draws and Holm-adjusted paired randomization tests. Five points was the prespecified practically important gap. For fixed-slate PPO, only 5 of 476 source groups changed Hit@8. An exact one-sided 98.33% upper bound on the fraction that could change is 2.57%, providing a conservative check on the narrow bootstrap interval. Across **15 independently trained head initializations**, the mean fixed-slate PPO increment was **+0.04 points**, with a two-way seed-and-source 95% interval of [-0.38, +0.46]. A second bootstrap grouped source components into 30 question-topic clusters. Its 95% interval for supervised over fused GraphSAGE was [+20.34, +26.83] points. [Seed results](seed-stress-results.json) · [Topic and subgroup checks](retrieval-results.json)

BM25 alone found a labeled source in the first eight for **59.9%** of source groups. The frozen fused pool reached **55.1%** at 50 candidates, limiting what its selectors could recover. The corpus includes 229 author-written questions and 295 questions generated from citation contexts. The human-authored subset gave BM25 70.4% and wide PPO 49.1%. Eight test questions in two groups referenced titles present in previous validation data. Removing both groups gave +23.52 points for supervised over fused and +0.07 for PPO over supervised. [Independent verification](independent-verification.json) · [LitSearch paper](https://aclanthology.org/2024.emnlp-main.840/)

## Training PPO on actual reading decisions

Three seeds each completed six updates on 64 different native research queries per update. These **1,152 on-policy sessions** produced 9,216 reading decisions. Each paper changed the next candidate set. The policy earned a scaled reward for fresh, relevant evidence and a one-time bonus for finding the labeled source. Both policies inherit the 34,208-query scientific-search pretraining and the same frozen graph and language models. Final checkpoints were fixed at update six.

| Held-out endpoint | Final online PPO | Starting PPO | Paired difference, pp | 95% interval, pp | Wins / losses / ties |
|---|---:|---:|---:|---:|---:|
| Labeled source opened | 116/236 | 119/236 | -1.27 | [-3.81, +1.27] | 3 / 6 / 227 |
| Source-grounded answer, evidence-first writer | 12/236 | 15/236 | -1.27 | [-2.97, +0.00] | 0 / 3 / 233 |

These 236 source groups had appeared in the one-shot retrieval diagnostic and had no previous adaptive run. The two policies chose different first papers on 36/236 questions and different complete reading paths on 207/236. The primary online source-recovery comparison gave p=0.5078. Its interval is inside the five-point practical margin. As a conservative check for sparse disagreements, the positive population benefit cannot exceed the proportion of queries where training alone succeeds. Its one-sided exact 95% upper bound was 3.25 percentage points. [Online protocol](online-protocol.json) · [Training history](online-training.json) · [Paired test results](online-results.json)

The native development comparison used the same 64 questions at all three seeds. Source recovery averaged 74.5% for the final policy and 77.1% for the starting policy, paired difference -2.60 points, 95% interval [-6.77, +0.52]. The external test assigned one seed to each question.

| External questions with a labeled source opened by read | 1 | 2 | 4 | 6 | 8 |
|---|---:|---:|---:|---:|---:|
| Starting PPO | 59 | 76 | 94 | 109 | 119 |
| Online PPO | 57 | 79 | 97 | 109 | 116 |

In the final policy's 236 test trajectories, 1,093 of 1,652 consecutive searches (66.2%) used identical search text after case and whitespace normalization. The planner averaged 2.9 distinct searches per trajectory. Candidate papers could still change as the agent opened papers and updated its graph anchors. The fixed-budget fallback also reuses the original question when the planner stops or successive reads yield no evidence. [Search repetition by agent](planning-audit.json)

![Sequential PPO training and held-out effects](../current/confirmatory-online-ppo.png)

## Graph and writer comparisons

On the first 240 questions, the ranked GraphSAGE agent opened a labeled paper on **138/240** and wide PPO on **135/240**. Ranked selection saw an average 2.6 screened titles per read. Wide PPO saw 49.7. Many correctly opened papers never yielded a released answer.

| Candidate source and selector | Source opened | Original writer passed | Evidence-first writer passed | Plausible reads |
|---|---:|---:|---:|---:|
| Screened ranked GraphSAGE | 53/96 | 4/96 | 6/96 | 83.9% |
| Supervised / GraphSAGE | 58/96 | 3/96 | 4/96 | 82.8% |
| PPO / GraphSAGE | 55/96 | 2/96 | 4/96 | 85.7% |
| PPO / hybrid text | 54/96 | 1/96 | 3/96 | 82.7% |
| PPO / citations | 57/96 | 1/96 | 5/96 | 83.1% |
| PPO / DeepWalk | 57/96 | 4/96 | 5/96 | 85.0% |
| PPO / MLP | 56/96 | 2/96 | 4/96 | 83.1% |
| PPO / GAT | 57/96 | 3/96 | 4/96 | 85.2% |

All eight rows use the same 96 questions. The six additional arms change either the candidate source or the selector, while holding the planner, read budget and writer fixed. These secondary counts give limited precision for ranking graph architectures. The graph encoders use frozen native checkpoints. DeepWalk uses two length-20 walks per eligible start on the external graph. The primary and ablation collection recorded **8,447 reads in 1,056 trajectories**. Every selected paper appeared on its shortlist and every evidence offset and hash verified. The corpus contained 563 readable records with empty titles, selected 21 times. [All graph results](../current/confirmatory-graph-surfaces.png) · [Trajectory review](TRAJECTORY-REVIEW.md)

**Grader audit.** On the HieRec question, the judge wrapped a correctly copied witness in quotation marks and the exact-match gate rejected it. Across 4,299 first-pass finding judgments, 2,076 had an exact match after removing one matched pair of outer quotes. After all other QA, support and navigation gates, the correction released 321 additional claims. Replaying the primary comparison gave **23/240 versus 23/240**, a paired difference of +0.00 points, 95% interval [-3.33, +3.33]. The software fix preserves verbatim source checking. The table above retains the originally registered grades. [Correction protocol and implementation rule](quote-fix-protocol.json) · [Correction results](quote-fix-results.json)

Two fresh runs of the original grader on all 960 saved primary outputs produced unanimous binary source verdicts for 943/960 and split verdicts for 17/960. Majority voting across all three grades gave +3.75 points for the primary answer comparison, 95% interval [+0.83, +6.67]. Repeated grades use identical questions, read paths, claims and evidence. With the quotation fix applied to every grade, majority voting gave **25/240 versus 22/240**, a difference of +1.25 points, 95% interval [-2.08, +4.58]. The automated judge can accept adjacent evidence or withhold an answer to a publication-identification question even when the right paper was opened. [Original repeat grades](grader-repeat-results.json) · [Corrected repeat grades](quote-repeat-results.json)

## Independent checks on retrieval and reading

A second experiment used 364 previously unused scientific-search queries with clicked source papers. The alternating method takes the next unseen BM25 result, then the next unseen wide-PPO result. Its ordering was fixed before scoring these queries.

| Graph | Queries | Fused GraphSAGE | Wide PPO | BM25 | Alternating BM25 and PPO |
|---|---:|---:|---:|---:|---:|
| External | 184 | 19.0% | 76.8% | 77.7% | 81.0% |
| Native | 180 | 17.2% | 72.8% | 71.7% | 78.7% |

The alternating method led both panels. Its gain over PPO on the external graph survived correction for six paired tests (Holm p=0.03906). Its gain over PPO on the native graph had Holm p=0.05232. Clicked sources are incomplete relevance labels. [Replication design](replication-protocol.json) · [All six contrasts](replication-results.json)

On QASPER, the same extractive reader was given the correct paper and evaluated against human answers to **1,113 questions in 388 papers**. Adding three question-ranked body paragraphs raised token F1 from **2.83 to 14.43** on a 0–100 scale, a paired gain of +11.60 points, 95% interval [+9.74, +13.56]. This measures the reading stage in isolation. It covers textual answerable questions and excludes yes/no-only cases. [Human-answer results](fulltext-results.json) · [QASPER paper](https://aclanthology.org/2021.naacl-main.365/)

![Independent retrieval and reader checks](../current/confirmatory-robustness.png)

The study ran **3,064 adaptive sessions** in total, including 1,152 on-policy training sessions, 384 native development sessions and 1,528 external test sessions. The frozen benchmark measures finding and supporting evidence for specific questions. Novel scientific hypotheses, cross-disciplinary discovery, and open-ended answer completeness still require other evidence. Reported cloud compute for this study was **$16.68**, or **$33.72** including the earlier runs. The final compute stopped 95 minutes after study start. [Billing receipt](billing.json) · [Reproduction commands and checkpoints](REPRODUCE.md)
