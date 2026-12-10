# Choosing a paper from the same reading state

All 13 selectors were evaluated on the same 40 choices, before reads 1 and 6 on each of 20 research questions. Every state offered multiple candidates. The 134 candidate abstract judgments were made without selector labels. A direct-evidence grade required a new concrete answer in the requested setting and a supporting verbatim abstract excerpt.

![Paired next-read results](results.png)

| Embedding advice | Direct with agent | Direct by following rank | Agent overrides | Difference, percentage points (95% family bootstrap) |
|---|---:|---:|---:|---:|
| SciBERT | 10/40 | 6/40 | 19/40 | +10.0 [+2.5, +17.5] |
| MLP | 8/40 | 9/40 | 15/40 | -2.5 [-10.0, +5.0] |
| GraphSAGE | 8/40 | 10/40 | 14/40 | -5.0 [-12.5, +0.0] |
| GAT | 10/40 | 11/40 | 13/40 | -2.5 [-10.0, +5.0] |
| DeepWalk | 10/40 | 9/40 | 15/40 | +2.5 [-5.0, +10.0] |
| All five | 9/40 | 9/40 | 13/40 | +0.0 [-7.5, +7.5] |

The titles-only agent selected direct evidence in 9/40 states. The SciBERT comparison had four net additional direct-evidence picks. The joint agent picked a different paper from its copy control 13 times. Eleven choices had a strictly lower aggregate rank and two broke a tie differently. The two policies tied on direct-evidence picks. These are automated next-read grades on ten families. The intervals are exploratory across six comparisons. The full trajectory harness evaluates whether choices improve completed answers.

## What an override looks like

Before the sixth read for a question about finding irregularly shaped clusters in noisy data, SciBERT and the MLP ranked RNN-DBSCAN first. GraphSAGE, GAT and DeepWalk ranked a paper about electrostatic forces first. Following the sum of the five ranks picked the electrostatics paper. The agent saw the same two candidates and chose RNN-DBSCAN. This decision shows exactly where the agent exercised discretion. [Recorded slate, ranks and chosen paper](q14-before-06.json)

## How to interpret the automatic grades

A matching excerpt can still address the wrong question. In one case scored as a success for the SciBERT agent, the question asked which scale parameters change the communities recovered from a graph. The grader accepted a sentence fragment about normalising simulations in a paper on parameter estimation. That excerpt gives no graph-community scale parameter. The 10/40 and 6/40 counts above preserve the frozen automated grading, and the blinded packet allows an independent reviewer to reassess all candidates. [Question, selected paper and accepted excerpt](q03-before-01.json)

[Machine-readable comparison](results.json) · [Blinded source review packet](next-read-review.json) · [Frozen inputs](protocol.json) · [Full trajectory status](../STATUS.md)
