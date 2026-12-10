# Overnight research runs

Updated 2026-12-09T08:00:05-08:00.

| PPO seed | Finished updates | Current training episodes saved | Latest validation coverage |
|---|---:|---:|---:|
| 0 | 2/50 | 0/32 | 0.9666666666666666 |
| 1 | 1/50 | 32/32 | 0.9333333333333332 |
| 2 | 1/50 | 0/32 | 0.9666666666666666 |

Active retrieval protocol: grounded-v7. Reward protocol: scoped-v2.

Active jobs: ppo-s1-u02 (PID 74289)

DeepWalk: complete

50k GAT: complete

Evaluation jobs:

- ranked-baseline: 1/20 questions saved
- all-methods: 1/20 questions saved
- paired-s0: 0/20 questions saved
- paired-s1: 0/20 questions saved
- paired-s2: 0/20 questions saved

Validation trajectory reviews: original 0, recovered 4, needs diagnosis 34

[Development comparison](trajectory-review/REPORT.md)

The final quality measure needs independent human grades. Validation coverage is an automated proxy.

[Event log](events.jsonl) · [Frozen questions](../../data_examples/research_overnight_20261209.json)
