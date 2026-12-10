# Embedding-context evaluation

Updated 2026-12-10 05:08:37 PST.

**276/300 fully graded trajectories.** The 13 embedding comparison arms account for 260 sessions. The deployed paper-vector PPO checkpoint and its standard ranked control add 40 sessions. All use 20 held-out questions and report 5, 10, 15 and 20 reads.

The native deployed harness has completed 40/40 reading trajectories. Recorded embedding decisions with at least two candidates have overridden their top recommendation 778/2175 times across linkable traces so far. These counts are operational progress.

| Arm | Fully graded | Reading completed | Reads recorded |
|---|---:|---:|---:|
| context-joint | 19/20 | 19/20 | 380 |
| copy-joint | 19/20 | 19/20 | 380 |
| titles | 18/20 | 19/20 | 380 |
| context-sage | 18/20 | 18/20 | 370 |
| copy-sage | 18/20 | 18/20 | 371 |
| context-gat | 18/20 | 18/20 | 360 |
| copy-gat | 18/20 | 18/20 | 360 |
| context-mlp | 18/20 | 18/20 | 360 |
| copy-mlp | 18/20 | 18/20 | 360 |
| context-deepwalk | 18/20 | 18/20 | 360 |
| copy-deepwalk | 18/20 | 18/20 | 360 |
| context-scibert | 18/20 | 18/20 | 360 |
| copy-scibert | 18/20 | 18/20 | 360 |
| deployed-ppo | 20/20 | 20/20 | 400 |
| deployed-ranked | 20/20 | 20/20 | 400 |

[Frozen experiment protocol](protocol.json) · [Full paper decision logs](test/)
