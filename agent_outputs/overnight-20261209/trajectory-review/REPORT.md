# Research-agent trajectory review

On three training-family questions, the original controller retained one excerpt across 24 reads. The revised controller retained 24 excerpts across the same 24 reads. Its 13 reported findings each reproduced a verified source sentence. The local reviewer rated 23 revised reads and two original reads as scientifically related. Its relevance grades were generous on adjacent fields.

| Retrieval and reading method | Related reads / 24 | Retained excerpts | Factual findings |
|---|---:|---:|---:|
| Original dense search | 2 | 1 | 0 |
| Dense and BM25 keyword search | 17 | 15 | 4 |
| Added title screening | 19 | 16 | 3 |
| Focused shortlist | 23 | 24 | 9 |
| Two required concepts on every query | 14 | 18 | 4 |
| Two required concepts on multi-sentence queries | 23 | 24 | 9 |
| Overnight configuration with source-quoted findings | 23 | 24 | 13 |

Each row used the same three queries, first with ranked selection and then with the same saved pilot PPO checkpoint. Each session had four reads. PPO had at least two candidate papers at all 12 of its decisions in the final row. These runs isolate changes to retrieval and writing. Performance of the newly trained PPO policies requires their separate held-out comparison. [Frozen queries](../../../data_examples/research_overnight_20261209.json) · [Original graded reads](calibrated-reviews/dense-v1/) · [Revised runs and source audits](grounded/grounded-v7/) · [All common-rubric assessments](final-reviews/)

## What the papers actually supported

- **Forecast intervals.** The original ranked trajectory started with algorithmic fairness and ended with speech-emotion recognition. The revised trajectory recovered conformal prediction for drug properties. That gives the agent an interval-construction method to investigate. It leaves coverage under changing time-series observations open. A literal index query combining forecasting or “time series” with “prediction intervals” or “conformal prediction” matched zero eligible abstracts in this snapshot. Alternative vocabulary could find more. [Original trajectory](pair-1/dense-v1/forecast-intervals-ranked/trace.json) · [Revised trajectory](grounded/grounded-v7/forecast-intervals-ranked/trace.json)
- **Replay buffers.** The revised ranked selector opened *Prioritized Experience Replay*. An earlier brief incorrectly attributed uniform sampling to the proposed method. The source explicitly assigns uniform sampling to prior work. The revised writer preserves that distinction by quoting the selected sentence. The examples establish a sampling comparison while leaving eviction under a fixed memory budget open. [Earlier brief](revised/topic-v6/replay-retention-ranked/brief.md) · [Corrected brief](grounded/grounded-v7/replay-retention-ranked/brief.md)
- **Staining across laboratories.** Both revised selectors opened a comparative review of stain normalization. Later reads included routine pathology workflows. Sharing a pathology setting offers little evidence about how to normalize a stain. This is an example where the automated related-read count overstates the scientific value of later choices. [Ranked trace](grounded/grounded-v7/stain-normalization-ranked/trace.json) · [PPO trace](grounded/grounded-v7/stain-normalization-ppo/trace.json)

## How retries and evaluation work

Every completed PPO update gets a review of its ten validation trajectories. Search drift, invalid paper choices, excerpt offsets, source hashes and claim support are checked. The reviewer reads the abstracts for flagged cases, two rotating validation families, and cases carried forward from a prior update. It records how often PPO had alternatives and the distribution of training rewards. [Review code](../../../scripts/review_checkpoint_trajectories.py)

A failed attempt stays on disk. A failure confined to the writing step can be repaired using the same evidence. For a failed reading path the agent retries the same question with a stricter title shortlist. If PPO still fails it can try ranked selection, with the switch recorded. When the reading path passes and only some statements or proposed experiments fail, the agent can return the previously verified findings alone. This revision requires zero additional reads. The query-only runner also identifies which parts of the input have direct extract-level support. The full-budget held-out comparisons keep their first attempts and attach a read-only audit. Independent human scoring remains open. [Run configuration](../active-retrieval.json) · [Live overnight status](../STATUS.md)

The reviewer matched four easy paper-relevance controls, three incremental-reward controls and four title-plausibility controls. The checks distinguish obvious matches and mismatches. The forecasting and pathology examples above show why the local model cannot establish final scientific relevance. [Paper and reward controls](controls-id/controls.json) · [Title controls](navigation-controls.json)

## Persistent-memory example

For the supplied multi-sentence prompt, the ten-read attempt found relevant memory systems but proposed a weak experiment. A stricter retry read three papers. Its source-supported findings describe RET-LLM’s read/write memory and Think-in-Memory’s storage of historical thoughts. The final brief withheld the proposed experiments and explicitly marked downstream-usefulness-based forgetting and the no-retraining constraint as unverified. The first attempt and the focused retry are both archived. Across the two attempts the agent spent 13 abstract reads. [Published brief](../../research_runs/persistent-memory-verified/brief.md) · [Attempt-by-attempt review](../../research_runs/persistent-memory-verified/review/review.json)

## What changed in the training reward

On the first full-size PPO rollout, the question asked which features and distance measures separate movement behaviors across recordings. The original reward model gave 2/2 to four papers, including one about cancer classification. A common word had been treated as evidence for a new result in the query's setting. I rescored all 20 decisions against their exact prior evidence banks. The revised reward retained the 13 zeros and three ones, and changed all four maximum scores to zero. It retained the expected 2, 0 and 0 on a new, duplicate and unrelated evidence control. This small calibration set leaves the possibility that the stricter rule rejects useful cross-disciplinary transfers. The previous rule and its trajectories remain archived. [Paired reward decisions with rationales](scoped-rewards-checked/comparison.json) · [Original training trajectory](../../../runs/overnight_20261209_grounded-v7_ppo_s0/update-1/train-0/trace.json)

The stricter reading retry now anchors its two required search concepts to words or phrases from the research query. A stain-normalization rerun recovered a color-normalization algorithm and adversarial stain transfer for histopathology. Another retry abstained on the movement question. All development retries are separate from the original six sessions in the table. [Staining retry](anchored-recoveries/stain-normalization/trace.json) · [Movement retry](anchored-recoveries/movement/trace.json)

## What passed review

All six raw briefs from the overnight configuration failed at least one proposed-experiment check. Reissuing each brief with only its supported factual findings cleared the six automated reviews. The 13 factual statements were retained. This repair used zero additional reads and did not establish whether the original research problems had been solved. All seven retrieval and writing configurations have a complete common-rubric audit for the same six sessions. [Original and repaired decisions](reviewed-development/summary.json) · [42 matched trajectory assessments](final-reviews/summary.json)

A separate short run completed one PPO update under the stricter reward, with eight selections over two training episodes. PPO had alternatives at all eight selections. Seven rewards were zero and one was one. The broad validation judge reported full facet coverage on two validation questions, while the stricter source audit found no direct answer on either. Both checkpoint answers are marked `direct evidence unresolved` and the review loop carries them forward. Their reading attempts remain available. This disagreement makes it premature to use the broad score as an accuracy result. [PPO update](../../../runs/overnight_20261209_scoped_review_smoke/history.json) · [Validation review](../../../runs/overnight_20261209_scoped_review_smoke/update-1/trajectory-quality/completed.json)

The production-size run reproduced the same 20 initial paper selections and excerpt IDs under both reward rules. All four maximum rewards were removed again during actual collection. Each seed starts from its own fresh policy and optimizer. [Revised training trajectory](../../../runs/overnight_20261209_grounded-v7_scoped-v2_ppo_s0/update-1/train-0/trace.json)
