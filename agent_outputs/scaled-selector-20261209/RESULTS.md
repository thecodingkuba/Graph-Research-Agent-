# Does training PPO on a larger scientific search base improve the research agent?

Ranked GraphSAGE had the highest observed end-to-end pass rate, **4/20 (20%)**. Graph-trained PPO passed **7/60 (11.7%)**, the same number as its search-trained initialization. The larger base improved PPO's top-three paper ranking relative to frozen MiniLM, but its research answers did not beat the ranked controller on these questions.

## Research answers on fresh questions

![Paper choices and answer quality by selector](final-agent-results.png)

Across the same test questions, graph training increased plausible reads from 80.8% to 82.8% and runs with a direct finding from 8/60 to 10/60. Both PPO checkpoints still passed 7/60. Their question-level outcomes moved in both directions. On bidirectional imputation, passes rose from 2/3 to 3/3. On graph-explanation faithfulness, they fell from 1/3 to 0/3. The automated judge scored these outcomes. The masked first-finding review below provides a separate check on directness.

[All 20 questions by selector, evidence yield and pass counts](agent-results-by-question.png) · [All 220 runs by seed, with per-read excerpt counts and original assessments](agent-results-detail.json)

The separate graph-method experiment has an interim comparison covering its first four questions. The snapshot compares evidence yield across 20 methods on those same four questions. Its answer-quality grades are pending. [Graph methods on the first four questions](../current/graph-surfaces-first-four.png) · [Per-read data for those 80 runs](../current/graph-surfaces-first-four.json)

| Paper selector | Passed | Runs with a direct finding | Plausible reads¹ | Passes by seed |
|---|---:|---:|---:|---|
| Ranked GraphSAGE | 4/20 (20.0%) | 6/20 | 80.2% | 4 |
| Frozen MiniLM | 1/20 (5.0%) | 3/20 | 84.7% | 1 |
| Supervised MiniLM | 8/60 (13.3%) | 10/60 | 82.9% | 3, 2, 3 |
| PPO before graph training² | 7/60 (11.7%) | 8/60 | 80.8% | 3, 2, 2 |
| PPO after graph training | 7/60 (11.7%) | 10/60 | 82.8% | 3, 2, 2 |

¹ The frozen evaluator requires a cited finding it considers direct, source integrity and at least 75% plausible paper choices. Percentages average the per-trajectory fractions. All arms received the same 20 questions. A three-seed result contains 60 trajectories on those 20 questions.

² Graph training improved validation from 3/30 to 6/30 passes and selected the graph-adapted checkpoint. An additional comparison, fixed before the validation result was inspected, measured the other PPO stage on the same test questions. The test difference was zero percentage points, with a 95% paired family-bootstrap interval of −6.7 to +6.7. Graph-trained PPO minus ranked GraphSAGE was −8.3 points (−25.0 to +6.7), and minus supervised selection was −1.7 points (−6.7 to +3.3). With ten families and automated grades these estimates are imprecise. [Primary results](graph-test.json) · [Additional comparison](graph-secondary-test.json) · [Paired intervals](comparison.json) · [Validation selection](graph-selection.json) · [Additional protocol](secondary-protocol.json)

## What the agent actually learned

- **Its choices stayed close to supervised ranking.** On the same 387 graph states, across three seeds, PPO chose the same paper as supervised selection 1,100/1,161 times (94.7%). It matched ranked GraphSAGE 470/1,161 times (40.5%). All these states offered two to four papers. Replaying the actual seed-zero PPO trajectories reproduced 400/400 actions. [Matched choices](matched-choices.json)
- **Very little training reward came from the final answer.** Across 576 graph episodes, per-read information gain contributed 2,795 reward points, opening a known clicked paper contributed 268, and final-answer success contributed 14. Only seven training episodes passed. The shortlist offered a known clicked source in 285/576 episodes and the agent opened it in 268 of those. These figures identify two limits on learning from this setup. The selector can choose only from papers it is offered, and it gets very little feedback about which choices produce a good final answer. [Verified optimizer rewards](reward-audit.json)
- **Useful reading and a useful answer sometimes diverged.** On optical-flow boundaries, PPO opened a paper containing a concrete boundary-preserving regularization method and stored that sentence. Its first draft finding instead reported a model's parameter count. On the channel-pruning question, ranked and supervised selection both produced a directly supported criterion for removing constant-output channels. On cold-start recommendation, the PPO trajectory wandered into protein networks and activity recognition. [Optical-flow evidence and draft](test/graph-u6-s0/q002/trace.json) · [Pruning answer](test/supervised-s0/q014/assessment.json) · [Recommendation trajectory](test/graph-u6-s0/q016/trace.json)

**Masked source review.** One Codex reviewer inspected the first four reads and the first released finding, or the first draft finding when none was released, on one seed-zero question per family and method. Across all 40 cases, 3/8 released first findings directly answered the question. Eight additional first findings judged direct had been withheld. Within the graph-trained PPO sample, its sole released finding gave background on imputation, while its withheld drafts included two direct findings. For example, a source-grounded sentence can still miss the particular mechanism the question asks about. This check covers first findings and has no independent human adjudication. [Masked inputs](review/packet.json) · [Grades and trajectory links](review/review.json)

## What trained

The preceding run trained its selector from scratch on 30 distinct questions. This run initializes from a pretrained text relevance model, teaches it scientific search, and adapts it on the real graph.

The agent accepts one research question. GraphSAGE, lexical search and citation links propose papers. The planner uses the current evidence bank to refine the next search. The selector chooses a title from the screened candidates, then the frozen Qwen reader opens its abstract, records evidence and writes a cited answer. Every arm used the same graph, reader, planner, screen, source checks and 20-read limit. The original ranked controller already benefits from a trained graph encoder.

| Phase | Training base | What the selector learns |
|---|---|---|
| Scientific search | 34,208 distinct queries, 342,080 query–paper pairs, 320,653 distinct papers across six keyword-defined subjects | A small trainable head on frozen MiniLM learns from graded Semantic Scholar clicks. Six supervised epochs precede four PPO epochs choosing three out of ten papers without replacement. |
| Graph adaptation | 192 further queries with 195 historically clicked sources in the frozen 50,000-paper graph, covering 75 graph topics | Each of three seeds follows its own policy for six updates of 32 queries and six reads each. The selector receives the planner’s current search terms, retrieval ranks and overlap with earlier reads. |
| Validation and test | 3,200 external validation searches, 283 external test searches, ten graph validation questions and 20 fresh research questions across ten families | Select search checkpoints by validation nDCG@3. Select the deployment PPO stage on graph validation, then run every comparison with frozen weights. |

Each seed completed 136,832 three-choice search episodes and 192 graph episodes. The graph reward gives 0, 1 or 2 for new information about the query, one bonus point the first time the agent opens a known clicked paper, and two bonus points for passing the final evidence and navigation check. The clicked paper IDs stay hidden from the selector. The 320,653 external training papers provide search supervision. The agent searches the project's 50,000 papers when answering questions. [Training protocol](protocol.json) · [Data and overlap checks](data-checks.json) · [SciRepEval](https://aclanthology.org/2023.emnlp-main.338/) · [Source dataset](https://huggingface.co/datasets/allenai/scirepeval/tree/781d35d1bf87253b3dcd0fadcb82bfbee9c244f1/search)

## Paper ranking in isolation

| Selector | nDCG@3 | Clicked paper at rank 1 |
|---|---:|---:|
| Pretrained MiniLM | 0.5403 | 65.0% |
| Supervised MiniLM | **0.5555** | 64.1% |
| MiniLM + supervised training + PPO | 0.5525 | 64.2% |

nDCG@3 rewards putting more heavily clicked papers near the top. On the same 283 test searches, PPO minus supervised was −0.0031, with a paired 95% query bootstrap interval of −0.0073 to +0.0009. The corpus passed exact query, title and paper-ID overlap checks across the retained search splits. Median length was five words both for external training and graph adaptation and 14.5 whitespace-delimited words for the fresh research questions. Clicks indicate interest in a paper and provide limited supervision for following a multi-step research question. [Paired results and subject breakdown](comparison.json) · [Search checkpoints by validation epoch](search-validation.json)

A coverage check found 41 of 888 QASPER training papers in the project graph. Among the 102 questions on those papers, zero had an annotated answer span or highlighted evidence of at least four words that exactly matched the available project abstract after normalization. QASPER targets questions about full papers. It supplied no labels to this run. [Coverage audit](qa-training-coverage.json) · [QASPER](https://huggingface.co/datasets/allenai/qasper)

## Verification and artifacts

All 576 training episodes, 60 validation episodes and 220 fresh test trajectories were verified. Every stored evidence excerpt matched its original abstract and offsets. All 72 repository tests passed. From the registered start to the last cloud app stopping took 101.6 minutes. Modal reported $8.65 for this run and $17.04 including the earlier suite, as of the billing receipt. Two local coordinator interruptions were recovered from saved work. A subsequent CPU-only startup failed before scheduling GPU work. [Verification](verification.json) · [Cloud billing](billing.json) · [Event log](events.jsonl)

The archived checkpoints include the search initialization, supervised model, search PPO and every graph PPO update for all three seeds. The 13 MB experience archive contains the candidate features, sampled action, old log probability, value and actual reward for every graph training step. [Selected checkpoint, seed zero](checkpoints/graph-u6-s0.pt) · [Optimizer experience](graph-training-experience.tar.gz) · [Archive checksum](experience-archive.json) · [Input fingerprints](inputs.json) · [Earlier experiment](../overnight-20261209/bounded-run/RESULTS.md)

From the repository root, with the trained graph, local reader and frozen model files available, run the research agent on a question with the selected checkpoint.

```sh
python scripts/run_research.py 'How can a recommender rank items for a new user with few interactions?' \
  --policy agent_outputs/scaled-selector-20261209/checkpoints/graph-u6-s0.pt \
  --retrieval grounded-v7 --reads 20
```

The actual CLI smoke test includes the generated brief and passages queued for source review. The verification command rechecks the primary and additional results against the project corpus and the archived optimizer inputs. [CLI output](cli-smoke/brief.md) · [Verification script](../../scripts/verify_scaled_agent.py)
