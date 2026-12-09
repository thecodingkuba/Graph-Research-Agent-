# December 9 research-agent experiment

[Live status](STATUS.md) · [Event log](events.jsonl) · [Experiment fingerprint](protocol.json) · [Question manifest](../../data_examples/research_overnight_20261209.json)

All methods use the 50,000-paper OpenAlex corpus. The assistant drafted 30 question families with two phrasings each. The split was recorded before training and reserves 15 families for training, five for validation and ten for testing. Final evidence coverage needs independent human grading.

| Work | Protocol | Output |
|---|---|---|
| Graph representations | Reuse the archived 50k GraphSAGE and MLP. Fit a matched 50k GAT on temporal citation splits with early stopping. Fit 256-dimensional DeepWalk on the same 50k snapshot. | [GAT log](logs/gat-50k.log) and [DeepWalk integrity check](deepwalk-audit.json) |
| PPO | Three seeds, 50 updates each, 32 training episodes per update, 20 reads per episode. Select the best checkpoint per seed using family-averaged validation coverage. | `runs/overnight_20261209_ppo_s{0,1,2}/` |
| Retrieval and controllers | Run 14 individual rankers and six controllers in independent reading sessions. Pool the top-five next-read candidates from every ranker at the initial state and after five reads. | `all-methods/` |
| Primary comparison | Compare each seed's validation-selected PPO checkpoint with the same ranked GraphSAGE controller on 20 held-out questions. Save briefs at 5, 10, 15 and 20 reads. | `paired-s{0,1,2}/` |
| Review | Export blinded briefs, candidate slates and training-reward calibration packets. Keep answer keys separate from reviewer files. | `review.json`, `next-read-review.json` and `reward-review-s{0,1,2}/` |

The supervisor rotates PPO seeds by update, interleaves baseline and full-matrix evaluation by question, and runs the GAT fit in parallel. It records completed training episodes and saves policy weights, optimizer state and random-generator state at update boundaries. GAT resumes at the last saved epoch. Evaluation resumes at completed sessions and questions. The model server runs on loopback.

The live status refreshes every 30 seconds while the worker is running. The first refresh at or after 8 a.m. Pacific also writes `morning-report.md`. The queue continues until the configured jobs finish. If the Mac loses power, the supervisor can resume after login.

## Trajectory review

The original dense runs remain archived. [The active protocol](active-retrieval.json) identifies the revised training configuration. Each version writes its three PPO seeds to separate run directories and its evaluation packets under `revisions/<protocol>/`. The supervisor checks every validation trajectory's paper choices, search direction, evidence provenance and cited findings after each PPO update. Flagged cases and two rotating families receive abstract-level review. Recovery uses the same question and read cap with stricter title screening, followed by ranked selection if PPO still fails. If only proposed experiments fail, the reviewer can publish the supported findings alone and archive the rejected directions. A validation answer with no directly supported part stays open even when its reading path passes. The next checkpoint revisits cases that required recovery or remain unresolved. Each update also reports how often PPO had multiple candidates to choose from and how much the training rewards varied. Held-out evaluation uses the first trajectory. After all test questions in a packet finish, a read-only audit records quality flags and checksums for every original test trajectory under `trajectory-audit/`. Independent human grading remains pending. [Development results](trajectory-review/REPORT.md)

The active PPO reward checks a proposed maximum against a new source quotation and the subject of the original query. The previous reward configuration and first collection are preserved under the original run names. The new seed directories include both retrieval and reward versions. [Reward calibration and trajectory examples](trajectory-review/REPORT.md)

## Publishing the completed run

The completion publisher checks the final suite marker, all three PPO histories and checkpoints, and all five evaluation packets. It pushes the run code, metrics, paper trajectories, quality audits and final models to the existing Git remote. The published run includes `RESULTS.md` and preserves any unresolved validation cases. A verified push writes `publication-receipt.json` locally with the branch and commit.
