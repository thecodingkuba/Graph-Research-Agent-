# Reproducing the study

Use the experiment branch and the repository Python environment. The project uses its archived 50,000-paper corpus and frozen GraphSAGE, GAT and MLP checkpoints. The original search manifests, cached query–title features and model assets come from the scaled-selector study. The external corpora are versioned separately. Dataset licenses and author credits accompany the original distributions. [SciRepEval](https://huggingface.co/datasets/allenai/scirepeval/tree/781d35d1bf87253b3dcd0fadcb82bfbee9c244f1) · [LitSearch](https://huggingface.co/datasets/princeton-nlp/LitSearch/tree/9573fb284a1026c998df47024b888a163f0f0e25) · [QASPER](https://aclanthology.org/2021.naacl-main.365/)

## Verify the released results

From a checkout of this branch, this command checks the reported retrieval rates, grounded answers, first-through-eighth-read recovery, policy checkpoint assignments and human-reference F1 using the committed artifacts. It uses the Python standard library and runs offline.

```bash
python3 scripts/verify_confirmatory_results.py --published
```

## Train and predict

The local feature builders use Apple MPS for the frozen transformer models. The external corpus encoder uses an L40S. Stage the project's existing Qwen, SciBERT, MiniLM, answerability and native graph assets with the original Modal staging helper before invoking the cloud stages. Input and output volumes must be new for a separate replication. The archived receipts refer to this completed study.

```bash
python scripts/prepare_litsearch_study.py
python scripts/prepare_confirmatory_queries.py
python scripts/encode_confirmatory_corpus.py
python scripts/cache_confirmatory_slates.py graph
python scripts/cache_confirmatory_slates.py
python scripts/train_confirmatory.py
python scripts/build_walk_index.py --data-dir runs/confirmatory-20261209/litsearch --out runs/confirmatory-20261209/litsearch-walk.pt --walks 2 --length 20 --seed 224
python scripts/prepare_confirmatory_surfaces.py
python scripts/predict_confirmatory.py
python scripts/predict_confirmatory.py surfaces
```

The title ranker starts with a frozen MiniLM cross-encoder and six epochs of supervised scientific-search head training. Native training adds a 96-unit title head correction and eight scalar candidate features, including question, gap, citation and embedding ranks. Each seed trains eight supervised epochs and then twelve PPO epochs. Go to the exact schedule and validation history for learning rates, minibatches, returns and checkpoint selection. [Training schedule](training-protocol.json) · [Validation curves](training.json)

The first PPO run samples eight papers without replacement from each fixed slate, rewarding the first matching clicked source by its rank discount. During *adaptive evaluation*, Qwen proposes gaps from accumulated evidence, the graph retrieval routes produce new candidates, and the selector acts greedily. The later online study trains on these evolving candidate sets and adds scoped information gain to its reward. [Primary protocol](protocol.json) · [Sequential training protocol](online-protocol.json)

## Run and score the agent

Run the cloud phases in the sequence below. Use each driver's `status` command to check progress and its `fetch` command after completion. Each fleet enforces the original absolute GPU cutoff. Gold source IDs enter local scoring or the native training controller's reward calculation. Agent workers receive the query, configuration and reusable weights.

| Phase | Driver and operation |
|---|---|
| 480 primary episodes | `python scripts/run_confirmatory_cloud.py launch` |
| 576 graph and selector ablations | `python scripts/run_confirmatory_cloud.py launch --secondary` |
| Two fresh grading passes on saved outputs | `python scripts/regrade_confirmatory.py launch` |
| True sequential PPO with six updates and paired test | `python scripts/prepare_online_followup.py`, then `python scripts/run_online_followup.py launch` |

```bash
python scripts/score_confirmatory.py --secondary
python scripts/export_confirmatory_traces.py
python scripts/score_repeated_grades.py
python scripts/check_quoted_witnesses.py
python scripts/check_quoted_witnesses.py --repeats
python scripts/score_online_followup.py
python scripts/replicate_lexical_reserve.py freeze
python scripts/replicate_lexical_reserve.py
python scripts/predict_confirmatory.py --cache-features
python scripts/stress_confirmatory_seeds.py
python scripts/stress_confirmatory_seeds.py --score
python scripts/evaluate_fulltext_reader.py
python scripts/plot_confirmatory_results.py
python -m pytest -q
```

All four figures can be reconstructed directly from the committed JSON results. Compact trajectories include every selected paper, offered candidate IDs, search gaps and exact evidence offsets. Upstream paper IDs, offsets and SHA-256 hashes identify original passages. Full LLM outputs and optimizer files were collected in the local study run directory. [Primary and ablation trajectories](agent-trajectories.jsonl.gz) · [Online PPO trajectories](online-trajectories.jsonl.gz) · [Per-query retrieval metrics](retrieval-per-query.json.gz) · [Source and read audit](navigation-audit.json)

For one research query, the standard runner recognizes the new wide-selector checkpoints. The evidence-first option uses passages from the opened papers to write a source-linked brief.

```bash
python scripts/run_research.py "Which methods learn what to retain in an agent's long-term memory?" --policy agent_outputs/confirmatory-20261209/checkpoints/ppo-s0.pt --evidence-first --reads 8 --fixed-budget
```
