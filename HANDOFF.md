# Handoff: where the project stands and what is left

Last updated 2026-12-06. Read this first if you are picking up the GAT retry, the research agent or
the write-up. The README has the full method descriptions and result tables; this file lists what
is left, how to set it up, and the traps we already hit.

## 1. Branches

| branch | state | contains |
|---|---|---|
| `main` | merged PRs #2, #3, #4 | data pipeline, splits, evaluation, GraphSAGE / MLP / GAT, 50k results over 3 seeds, GPU evaluation, graph heuristics, ablations, `--query-knn` stand-in edges, GAT negative result, clean graph view, figures, this file |
| `graph-baselines-ablations` | merged into `main` as PR #4 | (nothing new; start from `main`) |
| `milestone-3-research-agent` | pushed, no PR, branched from `main` **before** the graph work | budgeted research agent (simulation, scorers, tuning, first results) |

Start new work from `main`. Before working on the agent, rebase `milestone-3-research-agent` onto
`main` (see 4.1).

## 2. Setup: data and trained runs (no retraining needed)

```bash
pip install -r requirements.txt
mkdir -p data
curl -L https://storage.googleapis.com/cs224w-graph-agent-public-d64a5a/processed_50k.tgz | tar xz -C data  # data/processed_50k (~300 MB)
curl -L https://storage.googleapis.com/cs224w-graph-agent-public-d64a5a/runs_50k.tgz | tar xz             # runs/ (~95 MB)
pytest -q -m "not slow"                                                                                 # 40 tests, about 2 s
```

`runs/` has every run behind the README tables: config, weights (`model.pt`), per-query test
results (`per_query.pt`, the input to `scripts/compare.py`) and the `compare_50k_*.json` summaries.

| runs | what |
|---|---|
| `sage_deg_s{0,1,2}` | GraphSAGE + degree, the reference model |
| `sage_deg_knn100_s{0,1,2}` | **best trained model**: + text-kNN query edges, k = 100 |
| `sage_deg_knn{10,30,200}_s0` | k selection (validation) |
| `sage_deg_{directed,reverse,noage}_s*`, `sage_s*` | ablations (and no degree) |
| `mlp_s*`, `mlp_deg_s*` | text-only models |
| `heur_*` | PageRank, common neighbors, Adamic-Adar, personalized PageRank |
| `s8k_*` | 8k screening runs, including the 4 failed GAT settings |

## 3. Results in one table (test 2023–24, full ranking, 50k)

| method | MRR all | MRR cross | R@50 cross |
|---|---|---|---|
| Adamic-Adar (text kNN, k = 100) | **0.391** | 0.261 | 0.374 |
| common neighbors (text kNN) | 0.384 | **0.262** | 0.371 |
| personalized PageRank (text kNN) | 0.340 | 0.235 | 0.403 |
| **GraphSAGE + degree + kNN query edges (k = 100)** | 0.293 | 0.254 | **0.442** |
| GraphSAGE + degree | 0.276 | 0.250 | 0.430 |
| SciBERT cosine | 0.265 | 0.027 | — |
| GraphSAGE | 0.245 | 0.246 | 0.415 |
| MLP + degree / text-only MLP | 0.221 / 0.191 | 0.213 / 0.213 | — |

The story so far:

1. The graph beats text: GraphSAGE + degree vs MLP + degree is +0.055 MRR.
2. Every ablation hurts. Undirected edges matter most.
3. kNN query edges help: +0.017 MRR, and the best cross-group R@50 of any method.
4. Text-kNN overlap heuristics still beat every GNN on all links. A new paper has no edges, and a
   node-embedding decoder cannot count common neighbors.
5. The GNN and Adamic-Adar are complementary. Taking the better method per query would give 0.452
   MRR, and on the cross queries where Adamic-Adar is nearly blind, the GNN is 8× better.
6. In the agent, the static GNN finds about 12× more cross-group connections per inspected paper
   than semantic top-K.

## 4. What is left

### 4.1 Rebase the agent branch (about 20 min)

- `graph-baselines-ablations` is already merged (PR #4).
- Rebase `milestone-3-research-agent` onto `main`.
  - The conflicts will be in `README.md`: both branches edit "Open tasks", and the agent branch
    still lists heuristics, GAT and ablations as open.
  - Keep the agent branch's "Research agent" section and this branch's version of everything
    else.

### 4.2 GAT retry (optional; about 1.5–2 h, ~$1–2 on one L4)

**Why it failed before.** In `src/models/gnn.py`, `Encoder`'s `gat` branch has two problems:
- It is a plain `GATConv` with no separate root weight. A paper's own 770-d features must compete
  with its neighbors for attention. GraphSAGE has a root weight, so its own features always pass.
- Feature dropout and attention dropout share one value.

On 8k it either underfit (with dropout) or overfit (without). It was never run at 50k.

**Changes to make:**
1. In the `gat` branch, add a root term per layer: `x = conv(x, ei) + root(x)`, where `root` is an
   `nn.Linear(a, b)` stored in a parallel `ModuleList`. Optionally add a residual between layers.
2. Add an option for `GATv2Conv` (`from torch_geometric.nn import GATv2Conv`).
3. Add a separate `attn_dropout` (attention coefficients, e.g. 0.1) next to the feature `dropout`
   (0.2).
4. Thread the new arguments through `LinkModel.__init__`, `scripts/train.py` (flags, saved in
   `config.json`) and, on the agent branch, `load_link_model` in `src/agent/scorers.py`.
5. Add a test in `tests/test_models.py`: the forward pass works and the root term is used.

**What to run.** Compare against the best model, so use the same inputs:

```bash
python scripts/train.py --data-dir data/processed_50k --no-baselines --encoder gat --degree --query-knn 100 \
    --heads 4 --seed 0 --name gat_deg_knn100_s0          # pilot; also try --heads 8 or another attn dropout
# best pilot setting -> seeds 1, 2, then:
python scripts/compare.py sage_deg_knn100='runs/sage_deg_knn100_s[0-9]' gat='runs/gat_deg_knn100_s[0-9]' \
    sage_deg='runs/sage_deg_s[0-9]' --reference sage_deg_knn100 --data-dir data/processed_50k
```

Choose the setting on validation MRR (in `results.json` → `val_full`), never on test.

**What to expect.** GAT has the same blind spot as GraphSAGE: no edges for the query, and no
overlap counting. Realistically it matches GraphSAGE + kNN edges (0.293) or edges past it. The
interesting part is that, with kNN query edges, attention could learn which similar papers to
trust. That is worth a figure: attention weights on cross-group versus same-group neighbors.

**Then:**
- Replace the "GAT: negative result" section in the README.
- Add the GAT row to `fig_linkpred` in `scripts/make_figures.py`.
- Run `python scripts/make_figures.py --only linkpred`.

### 4.3 Research agent (Milestone 3; about 3–6 h)

The code is on `milestone-3-research-agent`: `src/agent/explore.py`, `src/agent/scorers.py`,
`scripts/run_agent.py` and `tests/test_agent.py`. The README section "Research agent" there
describes the simulation and the metric (eff@b = connections found / papers inspected) and has
the first results. A full run takes about 7 min on an M2 Pro:

```bash
python scripts/run_agent.py --data-dir data/processed_50k --gnn-runs 'runs/sage_deg_s*' --hybrid 0.5 --out runs/agent_cross_test.json
```

To do, in order:

1. **Use the best GNN.** `gnn_scorer` in `src/agent/scorers.py` builds the year graph with
   `year_graph(data, task, labels, direction, device)`. That call **silently drops the kNN query
   edges** of a `--query-knn` run. After the rebase, change it to
   `year_graph(..., device, cfg.get("query_knn", 0))`. Then run with
   `--gnn-runs 'runs/sage_deg_knn100_s*'`.
2. **Add an Adamic-Adar scorer and a GNN + Adamic-Adar scorer.**
   - Wrap `src/eval/baselines.adamic_adar(data, k=100)` the way `text_scorer` is wrapped. Use the
     SciBERT space for feedback.
   - Combine with the existing pattern in `hybrid_scorer`: `z(GNN) + w · z(AA)`, with w tuned on
     2022 only.
   - This is the most promising agent scorer, because Adamic-Adar is strong on first hits and the
     GNN is strong on cross-group links.
   - Note that in `cross` mode Adamic-Adar alone is weak (see the per-query numbers in section 3).
3. **Make adaptivity matter.** Adaptive feedback is currently only about +2% over static ranking.
   The README lists ideas:
   - score candidates by the link predictor starting from each hit
   - a larger δ (frontier) grid or a hard frontier
   - per-year stability
   - `--mode all`
   - optionally, update the predictor with observed outcomes
4. **Agent figure.** eff@b against budget (5, 10, 15, 20), one line per strategy, with a 95% CI.
   Follow the style in `scripts/make_figures.py`: one axis, the categorical palette, a legend plus
   selective direct labels.
5. Update the README section, then open a PR.

### 4.4 Write-up

- **Figures ready** in `figures/` (PDF + PNG):
  - `dataset`
  - `degree`
  - `network` (the 400 most-cited papers; GraphML for Gephi via `scripts/export_graph.py`)
  - `linkpred`
  - `ablations`
- **Still missing:** the agent figure and, if run, GAT.
- Every claim above has a paired bootstrap over queries. Δs and CIs are in the
  `runs/compare_50k_*.json` files and the README tables.
- Name the setting explicitly: inductive, cold-start reference prediction with a temporal split.
  Our numbers are not comparable to ogbl-citation2, where the query keeps some of its references.

### 4.5 Release

The proposal promises a permanent, citable data release (Hugging Face or Zenodo). Right now there
are only the public bucket links above. That takes about 30–45 min:

- `processed_50k` plus a dataset card
- the license
- the OpenAlex attribution

### Tabled

- An NCN-style pair-aware decoder: give the decoder the query–candidate common-neighbor overlap.
  This is the real fix for the gap to the heuristics, but it is a larger model change.

## 5. Traps we already hit

- **GPU memory (24 GB L4).** Five concurrent 50k runs ran out of memory, and a k = 200 run did not
  fit next to two others.
  - Use at most 3 GraphSAGE runs at once, or 2 with `--query-knn 100`, or 1 with k ≥ 200.
  - Expect GAT to need more.
  - Start a run only when ≥ 8 GB is free.
- **Speed.** One 50k run takes 10–20 min on an L4 (20–35 epochs at 20–45 s, early stopping on val
  MRR).
- **Cloud VM** (PyTorch CUDA image):
  - There is no `python3-venv`, so use `python3 -m pip install --user`.
  - Uninstall the image's `torchaudio` (`sudo python3 -m pip uninstall -y torchaudio`), or
    `transformers` crashes on import.
  - Always set an auto-shutdown (`sudo shutdown -h +N`), and delete the VM when done.
- **`gcloud storage cp` from a Mac** can fail a crc32c check on large files. Set
  `CLOUDSDK_STORAGE_CHECK_HASHES=never`, then verify with `gzip -t`.
- **Don't trust k chosen from one small value.** k = 10 and 30 looked like a negative result, and
  only k = 100 helped. Sweep before you conclude.
- **Leakage.** The test year's citations must never enter G_{y-1}. `snapshot()` handles this, and
  the tests check that kNN query edges and the degree feature keep it. Keep both invariants when
  you add features.
- **GPU evaluation** is bit-identical to CPU, because tie-break keys are drawn on the CPU
  generator. Keep that if you touch `src/eval/metrics.py`.
