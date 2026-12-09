# Does the graph research agent follow its question?

The experiment ran on a graph of 50,000 papers through 2024. All 160 held-out trajectories finished. The agent often found related papers but struggled to deliver a useful, directly supported answer. A blinded source review found a direct answer in two of ten sampled first findings that the automatic check released.

## Held-out results

Each controller saw the same 20 questions from ten topic families. PPO ran with three independently trained seeds (60 trajectories per retrieval setting). Each trajectory opened 20 abstracts. A pass required a direct finding with a matching source passage, an intact evidence trail, and plausible titles on at least 15 of the 20 reads. The language-model and extractive graders can both make mistakes.

| Controller | Passed | Produced a finding | Titles judged plausible |
|---|---:|---:|---:|
| Ranked GraphSAGE | 4/20 (20%) | 5/20 | 83.5% |
| Ranked GraphSAGE + title reranking | 2/20 (10%) | 2/20 | 90.5% |
| PPO | 8/60 (13%) | 11/60 | 81.8% |
| PPO + title reranking | 9/60 (15%) | 9/60 | 85.1% |

Ordinary ranked retrieval had the highest observed pass rate (4/20). With ordinary retrieval, the paired PPO-minus-ranked difference was −6.7 percentage points. With title reranking it was +5.0 points. Exploratory 95% intervals from resampling the ten topic families were −15.0 to +1.7 and 0.0 to +10.0 points, respectively. These results do not establish a consistent PPO advantage. [Paired comparison](paired-comparison.json)

The 160 trajectories recorded 3,200 reads of 1,199 distinct papers. All 2,418 stored evidence excerpts matched their source abstracts and offsets. A matching quote establishes provenance. Its relevance to the question requires separate judgment. [Per-question outcomes](by-question.json) · [Per-seed scores and integrity checks](verification.json)

## What the agent actually did

Before unmasking the controller and its automated score, Codex read the opening four titles and one cited finding for each of 40 trajectories. One question per held-out family was selected in advance, with seed zero in each arm. For an abstention the reviewer graded the first raw candidate if available. This single-reviewer check covers the first finding only. It is a small sample with repeated questions across arms. [Sampling plan](spot-check-plan.json) · [Masked findings](manual-review/packet.json) · [Individual judgments](manual-review/review.json)

| Arm | First findings released | Direct | Partial | Background or off-topic | Direct first candidates withheld |
|---|---:|---:|---:|---:|---:|
| PPO | 2/10 | 1 | 1 | 0 | 1 |
| PPO + title reranking | 2/10 | 0 | 0 | 2 | 1 |
| Ranked GraphSAGE | 4/10 | 1 | 2 | 1 | 1 |
| Ranked GraphSAGE + title reranking | 2/10 | 0 | 1 | 1 | 0 |

* **Useful reading.** For high-dimensional nearest-neighbor search the ordinary PPO agent opened four relevant indexing papers and found a cited comparison between the cost of high-quality hashing and greedy graph search. Its full trajectory still missed the navigation threshold. [Trace](test/ppo-u4-s0-ordinary/q06/trace.json) · [Assessment](test/ppo-u4-s0-ordinary/q06/assessment.json)
* **Wrong answer accepted.** Asked about separating observation noise from uncertainty in model parameters, a reranked PPO agent returned a paper distinguishing data uncertainty from *distributional* uncertainty. The quotation was accurate and the automated checker passed it. The requested parameter uncertainty was missing. [Assessment](test/ppo-u4-s0-titles/q04/assessment.json)
* **Useful answer withheld.** For deformable anatomical registration, three agents found a source describing inverse consistency and anti-folding constraints. All three withheld that answer. For cell tracking, agents also confused maintaining an object identity through an image sequence with biological cell identity. [Registration trace](test/ppo-u4-s0-ordinary/q00/trace.json) · [Cell-tracking trace](test/ppo-u4-s0-ordinary/q09/trace.json)

## Training and decisions

Three selectors resumed from update 3. At update 4, each learned from 32 fresh on-policy episodes under the existing scoped information-gain reward (0–2 per paper). The update included 96 training episodes, 1,920 paper decisions, then 30 validation trajectories using the new weights. The formal train/validation/test split contained 30/10/20 queries with disjoint topic families. On the ten validation questions across three seeds, updates 3 and 4 each passed 3/30 runs. Update 4 won the prespecified navigation tie-break. Title reranking passed 1/30 for PPO and 2/10 for ranked GraphSAGE. Paid training stopped under the validation quality rule before evaluating the frozen checkpoint on test. [Protocol](protocol.json) · [Checkpoint selection](validation-selection.json)

An early judge accepted a generic definition of concept drift as a detection method. The final rule requires a supporting quote and a positive answer-versus-no-answer margin from a separately pretrained extractive model. On development controls it rejected all five synthetic negatives and the real drift regression, and accepted two of three positives. It missed the compressed block index example. The controls are small and helped tune this rule. [Calibration](calibration.json) · [Development attempts](development) · [Real regression](validation-regression.json)

## Passage review and the example query

The title-reranked CLI now marks its brief as an automated draft. It also saves up to three passages from different papers the agent opened. Each passage spans at most two adjacent sentences, with the original source offsets and hash. These are leads for verification. A fixed four-query follow-up tested this step, including the submitted persistent-memory question. [Follow-up and reviewed example](reader-check/RESULTS.md) · [Real CLI run](reader-check/cli-validation/brief.md)

## Compute and reproducibility

Modal reported **$6.80** for this run, **$8.39** including the earlier pilot. The last research app stopped 46.2 minutes after the budget window began. The recorded apps all had zero live tasks at billing verification. When workers exceeded their host-memory limit, completed outputs were preserved and missing evaluations were retried. [Billing receipts](billing.json) · [Scheduler recovery](scheduler-retry.json) · [Source digests](source-digests.json)

The language model was Qwen2.5-3B Q4_K_M. The title reranker and extractive checker used pinned pretrained weights. The repository includes the GraphSAGE weights, the three PPO selectors for updates 3 and 4, update-4 optimizer snapshots, training traces, evaluation traces and judgments. Recreating trajectories also requires the processed corpus and pinned local model assets. [Title model](reranker.json) · [Answerability model](answerability.json) · [Frozen query manifest](../../../data_examples/research_overnight_20261209.json)
