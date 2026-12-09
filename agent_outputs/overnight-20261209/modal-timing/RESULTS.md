# Modal timing result

All three PPO seeds reached update 3 of 50. Each checkpoint contains 32 training episodes and 640 paper selections. Each was validated on its ten designated questions. Modal supplied 70 of the 96 training episodes and 27 of the 30 validation trajectories. The existing local runner supplied the rest. The five pilot and setup apps stopped with zero tasks. Modal reported **$1.59** in gross charges at 2026-12-09T20:00:14+00:00. The temporary input volume was removed. [Billing receipt](billing.json)

| Seed | Training episodes from Modal | Validation trajectories from Modal | Automated facet coverage |
|---|---:|---:|---:|
| 0 | 6 | 7 | 96.7% |
| 1 | 32 | 10 | 96.7% |
| 2 | 32 | 10 | 100% |

## Timing and decision

The corrected eight-L40S pilot requested 71 outstanding training episodes. It returned all 71 in **177 seconds**, including startup. The local trainer had already claimed one of those episodes. The slowest GPU shard took **137 seconds after the model was ready**. The PPO update and the first 20 validation trajectories brought the main job to **257 seconds**. A separate 86-second allocation finished seed 0 validation while the local trainer was also advancing it. All three regular trainer checkpoints were verified. [Main timing log](20261209T195107Z.jsonl) · [Seed 0 validation log](20261209T195626Z.jsonl)

The two-hour plan allowed roughly 120 seconds per round. For an optimistic estimate with workers kept warm, the measured work was 792 worker-seconds for 71 training episodes and 284 worker-seconds for 28 validation episodes. Scaling those rates to 96 training and 30 validation episodes and dividing by eight GPUs gives 172 seconds per round. Across 47 rounds that is **about 2 hours 15 minutes and $39** at $17.19 per fleet-hour, assuming perfectly balanced work. Startup, waiting between dependent stages, optimizer work, trajectory reviews, quality retries and held-out evaluation add overhead. That misses the time target and leaves the all-in cost uncertain. The local experiment continues with cloud spending stopped. [Modal rates](https://modal.com/pricing)

## Reproducibility

The workers used the frozen 50,000-paper graph, GraphSAGE weights, scoped reward, and Qwen2.5-3B Q4_K_M served by llama.cpp b13093. On the first GPU attempt, the server's 8 GiB prompt cache competed with the graph for the worker's 8 GiB RAM limit. The corrected workers disabled that host-side cache and seeded the application response cache from each seed's own local run. CUDA arithmetic and per-episode action random seeds can produce different trajectories from a serial Mac run. The sampled action, probability, value estimate, reward and source quotation were checked on import. All **27 cloud validation trajectories** used weights whose hashes matched the saved post-update selector. The coverage scores are automated. The supervisor runs a separate review of grounding and relevance before reporting final quality.

To reproduce the setup on the project Mac, run `python3 scripts/modal_ppo_worker.py` to stage the inputs. The paid entry point is `.venv/bin/python scripts/time_modal_ppo.py`. It reads the live checkpoints, reserves the maximum cost of the timed attempt against the cumulative $45 limit and stops at the ten-minute GPU deadline. The reservations in the ledger are spending limits. The billing receipt records reported charges.
