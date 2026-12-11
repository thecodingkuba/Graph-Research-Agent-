# PPO embedding-rank ablation

This experiment tests which Part One embedding ranking helps the same PPO reading agent gather more cited, question-relevant evidence under a 10-paper budget. It is distinct from the earlier LLM-advice study: each embedding condition has its own separately trained PPO policy.

## Controlled comparison

Each arm uses the same grounded-v7 retrieval and candidate generator, the same GraphSAGE-fused top-50 pool, the same LLM title screen (up to four candidates), reader, writer, question splits, and PPO training protocol. The PPO state remains 776-dimensional. Its embedding-route reciprocal-rank feature is replaced by the arm's ranking signal, computed over the original candidate pool. PPO then chooses among the screened candidates. After a read, the existing judge returns the 0/1/2 training reward.

The default arms are SciBERT, MLP, GraphSAGE, GAT, DeepWalk, and Joint. SciBERT ranks by gap-to-paper text similarity; the graph embedding methods rank by similarity to the closest eligible anchor; Joint sums the five within-pool ranks. Candidate retrieval remains fixed so the comparison isolates which rank signal PPO can use at selection time.

## Primary outcome

At the 10-read checkpoint, the facet grader gives each prespecified question facet a binary score. A facet receives 1 only when a released finding answers it and its cited excerpt supports that detail. The primary result is the mean number of distinct supported facets per 10-read run; dividing by 10 gives evidence efficiency per paper read. Report the answer pass rate as a secondary outcome. Confidence intervals resample training seeds and held-out topic families.

## Run

Prepare aligned, corpus-matched embedding tables, then run the matched matrix:

```bash
python scripts/prepare_context_vectors.py
python scripts/run_ppo_embedding_ablation.py \
  --updates 50 --episodes 32 --reads 10 --seeds 0 1 2
```

The default matrix trains six methods across three seeds, then evaluates each checkpoint on the same held-out questions. It writes traces, assessments, `summary.json`, and `RESULTS.md` under `runs/ppo-embedding-ablation/`. The defaults imply up to 288,000 training reads before validation, so use smaller values only for a labeled smoke run.

Plot completed results with:

```bash
python scripts/plot_ppo_embedding_ablation.py \
  runs/ppo-embedding-ablation/summary.json
```

The plotter accepts only a measured `summary.json`; it does not fill missing methods with estimates.
