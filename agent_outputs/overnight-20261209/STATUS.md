# Overnight research runs

Updated 2026-12-10T05:08:37-08:00.

| PPO seed | Finished updates | Current training episodes saved | Latest validation coverage |
|---|---:|---:|---:|
| 0 | 6/50 | 0/32 | 0.9666666666666666 |
| 1 | 5/50 | 29/32 | 1.0 |
| 2 | 5/50 | 0/32 | 1.0 |

Active retrieval protocol: grounded-v7. Reward protocol: scoped-v2.

Active jobs: ppo-s1-u06 (PID 54401)

DeepWalk: complete

50k GAT: complete

Evaluation jobs:

- ranked-baseline: 5/20 questions saved
- all-methods: 9/20 questions saved
- paired-s0: 0/20 questions saved
- paired-s1: 0/20 questions saved
- paired-s2: 0/20 questions saved

Validation trajectory reviews: original 1, recovered 11, needs diagnosis 146

[Development comparison](trajectory-review/REPORT.md)

The final quality measure needs independent human grades. Validation coverage is an automated proxy.

[Event log](events.jsonl) · [Frozen questions](../../data_examples/research_overnight_20261209.json)
