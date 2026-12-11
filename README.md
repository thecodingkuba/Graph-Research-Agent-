# Graph-Guided Scientific Discovery Agent

CS224W project: *Learning to Explore Academic Citation Networks*. The question: can graph neural
networks help a research agent identify emerging cross-disciplinary connections more efficiently
than text retrieval or classic graph heuristics?

**Status: Milestone 2 in progress.** Done: the data pipeline (OpenAlex papers and citations →
SciBERT node features → PyTorch Geometric graph), the temporal link-prediction splits and their
evaluation, the 50k-paper build, and GraphSAGE / GAT / text-only models compared over 3 seeds with
paired tests. On 50k papers, GraphSAGE with an in-degree feature beats both SciBERT cosine and the
text-only model, including on cross-group links. See [Results so far](#results-so-far) and
[Open tasks](#open-tasks).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Tested with Python 3.12, torch 2.10, torch_geometric 2.8.1 and transformers 5.0 on macOS (Apple MPS). CUDA
and CPU are picked automatically when available.

**OpenAlex access.** No credentials are required. OpenAlex now meters usage: anonymous requests
share a free daily budget per IP (≈ $0.10/day; one 200-result list page ≈ $0.0001), and the
default build uses about 60 requests. For heavier use, get a free API key at
<https://openalex.org/settings/api> and run `export OPENALEX_API_KEY=...`. The client picks it up
automatically. Anonymous clients may not use `cursor=` paging past the first page (HTTP 401), so
the pipeline uses basic `page=` paging. That is capped at 10,000 results per query, far more
than any single (year, group) query needs. Requests retry with exponential backoff on 429/5xx (honoring `Retry-After`). Other
4xx errors, such as an exhausted budget, fail loudly instead of retrying.

## Run the research agent

From the repository root, pass a single research question:

```sh
.venv/bin/python scripts/run_research.py "Which approaches help LLM agents learn what to retain or forget without retraining the base model?"
```

The command prints the path to a cited Markdown brief under `agent_outputs/research_runs/`. Its sibling `trace.json` records candidate IDs, retrieval ranks, each selection, search gaps, verified excerpt offsets, usage and the stop reason. The default controller combines BM25 and SciBERT retrieval with the citation graph and the archived GraphSAGE checkpoint. A frozen local model screens candidate titles against the query before the selector picks a paper. It reads up to ten distinct abstracts per attempt. The reviewer checks the reading path and claims against their cited excerpts. The runner saves each attempt under the output directory, retries failed reviews with stricter title screening, and discloses unresolved evidence gaps in the brief. The reviewed brief quotes findings from the original abstract sentences and identifies which parts of the query have direct support. When a reading path passes, the runner can retain supported findings while withholding weak proposed experiments without additional reads. The default GNN controller uses the PPO selector in `checkpoints/paper-graph-selector.pt`. Each shortlisted paper supplies a 768-dimensional SciBERT embedding of its title and abstract, its elementwise interaction with the question embedding, the full 256-dimensional projected GraphSAGE vector and eight search features. A shared 64-unit actor scores each paper, and inference takes the highest score. Only the selected paper enters the LLM reading budget. The text and graph encoders stay frozen during PPO training. The paper/graph pilot ran two PPO updates and 18 training decisions on the smoke manifest. Automated coverage tied on its single validation question, so the deployed checkpoint is update 1 (nine decisions). This pilot establishes end-to-end operation, and its scientific utility still needs evaluation. Use `--ranked` for the first-on-the-list comparison. To run the earlier title-based selector, pass `--policy runs/research_ppo_local/best.pt`. That earlier pilot used one seed and two PPO updates, each with four four-read episodes. Its 32 training decisions exercise the selector on two question families. Validation tied across updates, so the runner uses the first checkpoint (16 decisions) when given the pilot’s best.pt. The memory question is a development example. The overnight experiment preserves the first held-out response for each arm and reading budget. [Development replay report](agent_outputs/overnight-20261209/trajectory-review/REPORT.md)

Each saved `assessment.json` also reports `yield_at_10`: the count of the first ten read papers that add a new, query-relevant point grounded in that paper's verified abstract excerpts. Repeated or merely topical reads score 0. The LLM judge sees only the query, earlier verified excerpts and the current paper's verified excerpts. Assessments with fewer than ten reads report the observed count and mark `yield_at_10_complete` false; `yield_at_10_fraction` is the share of observed reads that scored 1, so do not compare it as a complete @10 result unless ten reads were assessed. This is a separate evaluation metric from PPO's 0–2 training reward and from the final-answer pass check.

**Runtime.** This workspace has the 50k data and checkpoint archives, cached SciBERT, and a local Qwen2.5-3B-Instruct Q4_K_M model served by llama.cpp b13093. Each query starts a loopback-only llama.cpp server and shuts it down on completion. On another machine, unpack the [project archives](HANDOFF.md) and set `RESEARCH_LLM_URL` to an OpenAI-compatible chat server's `/v1` URL and `RESEARCH_LLM_MODEL` to its model ID. JSON-object output is required. Use `RESEARCH_LLM_KEY` only when the endpoint requires authentication. A configured remote provider receives the query and selected evidence. For automatic local startup on macOS, place the llama.cpp release directory containing `llama-server` under `~/.cache/graph-research-agent/llama-<version>/` and the GGUF weights at `~/.cache/graph-research-agent/qwen.gguf`.

**Train and compare.** The supplied manifest exercises disjoint question families for training, validation and testing. A one-update smoke run verifies the optimizer and judge. Use a larger, independently reviewed manifest for research results. Choose new output directories for each run.

```sh
.venv/bin/python scripts/train_research_policy.py data_examples/research_smoke.json \
  --paper-graph --updates 1 --episodes 2 --reads 2 --out runs/my-selector

.venv/bin/python scripts/evaluate_research.py data_examples/research_smoke.json \
  --policy runs/my-selector/best.pt --budgets 5 10 15 20 \
  --next-read random degree cosine pagerank ppr common adamic \
  --out agent_outputs/research_runs/my-comparison
```

During training a frozen local judge receives the original query, prior evidence and new verified excerpts. It assigns one information-gain reward (0, 1 or 2) to each selected paper. The overnight run sets `--reward-protocol scoped-v2`, which checks proposed maximum rewards against the query and a verifiable quotation. During validation a separate prompt estimates answer coverage to select the checkpoint. The query-only runner uses a separate review prompt to check the final trajectory and brief. Reviewers independently grade copies of `review.json` (briefs) and `next-read-review.json` (pooled candidates). Keep `review-key.json` separate, preserve individual reviews and reconcile disagreements in an adjudicated copy. Use `scripts/score_research.py --key … --adjudicated … --next-read …` to compute family-averaged coverage, paired bootstrap intervals, claim-level citation support, hard-constraint violations and next-read direct-evidence rates. For judge calibration, `.venv/bin/python scripts/review_research_rewards.py runs/my-selector --out runs/my-selector/calibration` exports a blinded sample with the previous evidence bank, new excerpts and a separate judge key. Its pairs file contains distinct reads tied at 2 under the same prior evidence when the sample contains such pairs.

**Other methods.** The CLI exposes all 14 ranking configurations and six research controllers via `--method`; the evaluator accepts them via `--arms`. Pass matching GAT and MLP checkpoints to the evaluator with `--gat-run` and `--mlp-run`. A 50k GAT comparison requires a 50k GAT fit; the archived GAT screen is 8k. Build DeepWalk on the same corpus and cutoff with `scripts/build_walk_index.py --data-dir data/processed_50k --out runs/walk-50k.pt`, then pass `--walk-index runs/walk-50k.pt`. [Architecture and evaluation plan](agent_outputs/plan.md)

## Run

```bash
python scripts/build_dataset.py                       # full default build (~8k papers)
python scripts/build_dataset.py --per-year 20 \
    --raw-dir data/raw_small --out-dir data/processed_small   # ~400-paper smoke test
python scripts/build_dataset.py --help                # all options
```

Useful flags:
- `--start-year/--end-year` (default 2015–2024)
- `--per-year` (papers per year per group, default 400)
- `--groups` (JSON `{name: OpenAlex filter}`)
- `--batch-size`, `--max-length`, `--device`
- `--skip-collect` (reuse raw files)
- `--force-collect`
- `--limit` (debug)

Both stages are resumable. Collection writes one JSONL file per (year, group) plus a `.done`
marker. Embeddings are written in 1024-row shards. Re-running the command after an interruption
skips completed work.

**Download the 50k build instead of rebuilding it** (about 300 MB; includes the splits, not the
embedding cache):

```bash
mkdir -p data
curl -L https://storage.googleapis.com/cs224w-graph-agent-public-d64a5a/processed_50k.tgz | tar xz -C data   # -> data/processed_50k
curl -L https://storage.googleapis.com/cs224w-graph-agent-public-d64a5a/raw_50k.tgz | tar xz -C data         # -> data/raw_50k (optional)
curl -L https://storage.googleapis.com/cs224w-graph-agent-public-d64a5a/runs_50k.tgz | tar xz                 # -> runs/ (all trained runs, ~95 MB)
```

Tests: `pytest -q`. The test marked `slow` downloads and runs SciBERT; use `-m "not slow"` to skip it.

## Pipeline

```
OpenAlex API ──► data/raw/works_<year>_<group>.jsonl      src/data/openalex.py
            ──► papers table + citation edge list          src/data/preprocessing.py
            ──► SciBERT embeddings (sharded cache)         src/data/embeddings.py
            ──► PyG Data + metadata in data/processed/     src/data/graph.py
            ──► validation checks + summary                src/data/validate.py
```
`scripts/build_dataset.py` runs all stages.

### 1. Paper selection (`openalex.py`)
For each publication year and each *group*, the pipeline takes the top-N works (type
article/preprint) by citation count. The default groups are:

| group     | OpenAlex filter |
|-----------|-----------------|
| `ml`      | primary-topic subfield ∈ {Artificial Intelligence (1702), Computer Vision & Pattern Recognition (1707)} |
| `compbio` | primary topic ∈ {Genomics & Phylogenetic Studies, Protein Structure & Dynamics, Computational Drug Discovery, Gene Regulatory Network Analysis, Gene expression & cancer classification, Bioinformatics & Genomic Networks, Single-cell & spatial transcriptomics, ML in Bioinformatics, Genetics/Bioinformatics/Biomedical Research} |

Computational biology is selected by *topic*, not subfield, because the life-science subfields
(e.g. Molecular Biology) are dominated by wet-lab work. Taking the top-cited papers per year keeps
the internal citation graph dense and the years balanced; uniform random sampling at this size gives
an almost edgeless graph.

### 2. Preprocessing (`preprocessing.py`)
- OpenAlex IDs are normalized (`https://openalex.org/W123` → `W123`), and duplicates (a paper
  returned by two queries) are merged.
- Abstracts are rebuilt from OpenAlex's `abstract_inverted_index`. Missing values become `""`,
  and papers with no title or year are dropped.
- **Node order:** papers are sorted by `(year, openalex_id)` and `node_idx` is the row number. The
  embeddings, the graph tensors and `papers.parquet` all follow this order.
- **Edges:** if paper A lists B in `referenced_works` and both are in the dataset, the pipeline
  adds A → B (`edge_index[0]` = citing, `edge_index[1]` = cited). References outside the dataset
  are dropped. Self-loops and duplicate edges are removed.

### 3. Node features (`embeddings.py`)
- The model is `allenai/scibert_scivocab_uncased`, used frozen with `torch.inference_mode()`.
- The input text is `title + ". " + abstract`, or the title alone when the abstract is missing. It
  is truncated to 512 tokens.
- **Pooling: mean over non-padding tokens** of the last layer. Without fine-tuning, BERT's
  `[CLS]` vector is only trained for next-sentence prediction, so mean pooling is the more
  reliable sentence representation.
- Inputs are batched and length-sorted within each shard to reduce padding, then put back in node
  order.
- A manifest stores a hash of the ordered ID list, the model and the max length. If the dataset
  changes, stale shards are discarded automatically.

### 4. Graph and outputs (`graph.py`)

`data/processed/`:

| file | contents |
|------|----------|
| `graph.pt` | `Data(x=[N,768], edge_index=[2,E], year=[N], edge_year=[E], field=[N], subfield=[N], topic=[N])` |
| `papers.parquet` | row *i* = node *i*. Columns: `node_idx, openalex_id, title, abstract, year, publication_date, doi, type, language, primary_topic/subfield/field/domain, concepts, selection_group, cited_by_count, referenced_works` |
| `edges.parquet` | `src_idx, dst_idx, src_id, dst_id, edge_year` |
| `id_to_idx.json` | OpenAlex ID → node index |
| `label_vocab.json` | integer label → name for `field`, `subfield` and `topic` (`-1` = missing) |
| `dataset_info.json` | build config, selection filters and preprocessing stats |
| `embeddings/` | shard cache (can be deleted once `graph.pt` exists) |

`edge_year` is the citing paper's publication year, i.e. when the edge appeared. It's there so
snapshots `G_t` can be built later. Load the dataset with:

```python
from src.data.graph import load_dataset
data, papers = load_dataset("data/processed")
```

### 5. Validation (`validate.py`)
After saving, the build reloads the files from disk and checks:
- every node has exactly one finite, non-zero 768-dimensional embedding
- metadata rows match `num_nodes`, `node_idx == 0..N-1`, and IDs are unique
- edge indices are within `[0, N)`, with no self-loops and no duplicate edges
- **direction and completeness:** the edge set equals the set of in-dataset `referenced_works`
  pairs (u → v ⇔ u cites v)
- `year`, `edge_year` and the field/subfield/topic labels match the metadata

Any failure aborts the build. The script then prints a summary with counts, degree statistics,
cross-field edge share and example papers.

## Known limitations and decisions

- **Selection bias / leakage.** Papers are chosen by *present-day* `cited_by_count`. That only
  affects *which* papers are in the dataset; citation counts are never used as features. It does
  bias the dataset toward papers that later became influential, which matters for interpreting
  temporal link-prediction results. `cited_by_count` stays in `papers.parquet` for reference only.
  Don't use it as a feature.
- **Retrospective labels.** OpenAlex topics and fields are assigned by a current classifier, not
  at publication time. SciBERT was pretrained on papers up to 2019. Both are mild sources of
  temporal leakage, as the proposal notes.
- **Citations to "newer" papers.** About 5% of edges point to a paper with a later
  `publication_year`. Inspection shows these are real citations where OpenAlex merged versions and
  dates the work by a later reprint (for example, AlexNet (2012) is dated 2017 via its CACM
  reprint). The edges are kept and counted in the summary. Snapshot code should keep only nodes
  with `year <= t` and edges with `edge_year <= t` whose endpoints both exist.
- **Missing abstracts.** About 17% of papers have no abstract in OpenAlex (publisher
  restrictions). Their embedding uses the title only.
- **Fields.** With the default groups, `primary_field` is mostly two-valued (Computer Science vs.
  Biochemistry/Genetics/Molecular Biology, plus a few others). `subfield` and `topic` give finer
  labels for defining "cross-disciplinary".
- **Scale.** The default build targets about 8k papers, below the proposal's 50–100k. The 50k
  build (`--per-year 2500`, 50,000 papers, 447k edges) is the one results are reported on. Cost
  grows linearly, and an API key is recommended beyond roughly 50k papers.

## Splits and evaluation

```bash
python scripts/build_splits.py                 # -> data/processed/splits/, then prints baseline results
python scripts/build_splits.py --help          # years, negatives, cross label
```

**Task: predict a new paper's references.** A paper's reference list is fixed at publication,
so pairs of papers that both exist at year t gain almost no new edges by t+1. The edges that
appear in year t+1 come from new papers. Each target year y is therefore one task
(`src/data/splits.py`):

- The observed graph is the snapshot G_{y-1}: papers with year ≤ y-1 and the edges among them.
  `snapshot(data, t)` keeps global node indices and adds a `node_mask`.
- Queries are the papers published in year y. Positives are the papers of G_{y-1} they cite. The
  model sees the query's text embedding and G_{y-1}, never the query's own edges. This is the
  inductive setting of ogbl-citation2.
- References from a query to papers outside G_{y-1} are excluded and counted in the task stats.
  These are same-year papers (about 8% of references) and reprint-dated "newer" papers.
- The default splits are train 2016–2021, validation 2022 and test 2023–2024.
- **Cross-disciplinary** means the two papers have different labels. `--cross-label` selects
  `group` (ml vs compbio, the default), `field` or `subfield`. The default avoids the field label,
  because it splits compbio into Biochemistry vs Pharmacology.
- Each query stores 100 fixed negatives from G_{y-1}: half from the other label, half from the
  same label. Training should sample fresh negatives instead of reusing these.

Outputs in `<data-dir>/splits/`: `splits.pt` (load with `load_splits`), `splits_info.json`
(config and per-year statistics) and `positives.parquet` (a readable list of positives with a
`cross` flag). `validate_splits` runs before saving.

**Evaluation (`src/eval/metrics.py`).** A model is wrapped as
`score_fn(query [B], candidates [C] or [B, C]) -> scores [B, C]`. `evaluate(tasks, make_score_fn,
data, labels, mode=...)` builds one score function per task, so each task can use its own
snapshot.

- `mode="full"` ranks every paper of G_{y-1}. This gives the headline numbers. `"sampled"` ranks
  each query's positives plus its stored negatives.
- Metrics are MRR, AP, P@K and R@K, computed per query and macro-averaged. Pass `ci=True` for
  bootstrap 95% confidence intervals.
- Two subsets are reported. `all` uses every positive. `cross` ranks only the papers with the
  other label against the query's cross positives, skipping queries that have none.
- Ties are broken at random with a fixed seed, so coarse scores such as degree get their expected
  value rather than benefiting from candidate order.
- `device="cuda"` / `"mps"` runs the sorting and metrics on the GPU. The numbers are identical on
  every device: the tie-breaking keys are always drawn on the CPU, and a test checks this. Training,
  `scripts/train.py` and `scripts/compare.py` use the GPU automatically. On the 50k validation year
  this cuts evaluation from 13.7 s to 5.2 s on an M2 Pro.

Sanity baselines are in `src/eval/baselines.py`: random, in-degree inside the snapshot, and SciBERT
cosine. Test results with full ranking on the default 8k build:

| method | MRR (all) | R@50 (all) | MRR (cross) | R@50 (cross) |
|---|---|---|---|---|
| random | 0.014 | 0.009 | 0.003 | 0.010 |
| in-degree | 0.119 | 0.087 | 0.154 | 0.394 |
| SciBERT cosine | 0.333 | 0.201 | 0.039 | 0.070 |

Text similarity is the strongest of these for ordinary citations but weak for cross-group ones.
On those, even raw popularity beats it. This is the gap the graph models need to close. The cross
subset has only about 140–170 queries per year, so report CIs.

## Models and training

```bash
python scripts/train.py --encoder sage           # GraphSAGE + MLP decoder (proposal default)
python scripts/train.py --encoder gat
python scripts/train.py --encoder mlp            # text-only: same model with no message passing
python scripts/train.py --encoder sage --degree --seed 1 --name sage_deg_s1   # best model so far
python scripts/train.py --help                   # direction, age, degree, aggregation, sizes, ...
```

- **Encoder** (`src/models/gnn.py`): 2-layer `sage`, `gat` or `mlp`. GraphSAGE aggregation is
  `--aggr mean` (default), `sum` or `max`. The input is standardized SciBERT plus the paper's age
  relative to the target year (`--no-age` drops the age). Edges are undirected by default
  (`--direction`).
- **In-degree feature** (`--degree`): log(1 + citations received inside G_{y-1}) / 4. Mean
  aggregation cannot count neighbors, so without it a GNN cannot see popularity. A query is not in
  G_{y-1}, so its in-degree is always 0, and nothing about its own references leaks (a test
  checks this).
- **Decoder:** `mlp` is σ(MLP([z_u ‖ z_v])) with one hidden layer, as in the proposal. Its first
  layer is split so full ranking stays cheap. `dot` is the alternative.
- **Training** (`src/models/train.py`): each step takes a minibatch of one training year's
  positives. The encoder runs full-batch on that year's snapshot, so queries never see their own
  edges (a test checks this). Each positive gets 5 fresh negatives, half from the other group.
  The loss is BCE. The best epoch is chosen by validation MRR, with early stopping (patience 5).
- **Outputs:** `runs/<name>/` (gitignored) holds `config.json`, `history.json`, `results.json`
  (val/test, full and sampled, with CIs), `per_query.pt` (per-query metrics) and `model.pt`.

**Comparing models (`scripts/compare.py`).** Train each model with several `--seed`s, then:

```bash
python scripts/compare.py mlp='runs/mlp_s*' sage_deg='runs/sage_deg_s*' --reference mlp --baselines
```

Each `NAME=GLOB` is one model, and the matching runs are its seeds. The script prints the mean ± sd
over seeds, and a paired bootstrap of (model − reference) on per-query metrics averaged over seeds
(`metrics.paired_bootstrap`). Matching queries cancels out query difficulty, so this test is much
tighter than comparing two separate CIs. `--baselines` adds in-degree and SciBERT cosine, and
`--out` writes JSON.

### Results so far

**50k build, 3 seeds per model.** Test 2023–24, full ranking over about 40k candidates, with 9,751
queries (2,106 with cross-group positives). The numbers are mean ± sd over seeds. Δ is the paired
bootstrap difference against the text-only MLP, with its 95% CI.

| model | MRR (all) | R@50 (all) | MRR (cross) | R@50 (cross) | Δ MRR all vs MLP | Δ MRR cross vs MLP |
|---|---|---|---|---|---|---|
| in-degree | 0.093 | 0.067 | 0.117 | 0.287 | | |
| SciBERT cosine | 0.265 | 0.128 | 0.027 | 0.041 | | |
| text-only MLP | 0.191 ± 0.009 | 0.151 | 0.213 ± 0.014 | 0.388 | (reference) | (reference) |
| MLP + degree | 0.221 ± 0.008 | 0.171 | 0.213 ± 0.004 | 0.389 | +0.030 [+0.026, +0.033] | −0.001 [−0.007, +0.005] |
| GraphSAGE | 0.245 ± 0.015 | 0.197 | 0.246 ± 0.023 | 0.415 | +0.055 [+0.051, +0.058] | +0.033 [+0.025, +0.040] |
| **GraphSAGE + degree** | **0.276 ± 0.007** | **0.218** | **0.250 ± 0.004** | **0.430** | **+0.086 [+0.081, +0.090]** | **+0.036 [+0.029, +0.044]** |

Paired tests with GraphSAGE + degree as the reference:

- **vs SciBERT cosine:** +0.011 MRR on all links [+0.002, +0.020], p = 0.014, and +0.089 R@50. On
  cross links the gap is +0.22 MRR.
- **vs plain GraphSAGE:** +0.031 MRR on all links [+0.028, +0.034]. On cross links, +0.004 MRR,
  which is not significant (p = 0.17), and +0.015 R@50 [+0.009, +0.021].

How to read these:

- **The graph helps once it is dense enough.** At 8k, GraphSAGE and the text-only MLP tied on
  cross links. At 50k, message passing adds +0.03 cross MRR in every comparison.
- **The degree feature helps ordinary links, not cross links.** It adds about +0.03 MRR on all
  links for both models. It does not change cross-link MRR, but it makes GraphSAGE much more
  stable across seeds (sd 0.007 instead of 0.015).
- **GraphSAGE + degree is the first model to beat SciBERT cosine on all links,** although only
  narrowly on MRR. Its larger advantage is recall: R@50 is 0.218 against 0.128.
- Absolute numbers are lower than at 8k because the candidate pool is about 6× larger. They are
  not comparable across builds, or with ogbl-citation2's sampled-negative MRR.

**8k screening, single seed.** The 8k screening runs were used to choose what to run at 50k.
Test MRR on all / cross links:

| model | all | cross |
|---|---|---|
| text-only MLP | 0.247 | 0.314 |
| MLP + degree | 0.271 | 0.371 |
| GraphSAGE (mean) | 0.282 | 0.376 |
| GraphSAGE + degree | 0.304 | 0.369 |
| GraphSAGE + degree, `sum` / `max` | 0.230 / 0.258 | 0.357 / 0.341 |
| GAT + degree, best of 4 settings (8 heads) | 0.183 | 0.291 |

Sum and max aggregation were worse than mean and were dropped. GAT remains far behind in every
setting tried (default, `--lr 3e-4`, 1 head without dropout, and 8 heads), so it was not run at 50k.

### Graph heuristics

```bash
python scripts/eval_heuristics.py --data-dir data/processed_50k     # tunes k on 2022 -> runs/heur_<name>/
python scripts/compare.py sage_deg='runs/sage_deg_s[0-9]' aa='runs/heur_adamic-adar' \
    cn='runs/heur_common_neighbors' ppr='runs/heur_personalized_pagerank' --reference sage_deg --baselines
```

The heuristics are the "handcrafted graph features" comparison from the proposal
(`src/eval/baselines.py`, no training). A query paper is new and has no edges, so its
neighborhood is defined as its **k SciBERT-nearest papers in G_{y-1}**. The heuristics are then:

- **Common neighbors:** |kNN(q) ∩ N(v)|.
- **Adamic-Adar:** each shared neighbor w counts 1 / log(1 + deg w).
- **Personalized PageRank:** a random walk with restart to kNN(q), on the undirected G_{y-1}.
- **PageRank:** global, the same for every query.

k is chosen on 2022 from {5, …, 200} by the mean of all-link and cross-link MRR, which picked k =
100 for all three kNN heuristics.

Test 2023–24, full ranking. Δ is the paired bootstrap difference against GraphSAGE + degree (3 seeds).

| method | MRR (all) | R@50 (all) | MRR (cross) | R@50 (cross) | Δ MRR all | Δ MRR cross | Δ R@50 cross |
|---|---|---|---|---|---|---|---|
| PageRank | 0.052 | 0.022 | 0.049 | 0.139 | −0.225 | −0.201 | −0.291 |
| personalized PageRank | 0.340 | 0.224 | 0.235 | 0.403 | +0.064 [+0.058, +0.071] | −0.015 [−0.025, −0.005] | −0.026 [−0.040, −0.012] |
| common neighbors | 0.384 | 0.253 | **0.262** | 0.371 | +0.108 [+0.101, +0.114] | +0.012 [+0.002, +0.023] | −0.059 [−0.074, −0.045] |
| **Adamic-Adar** | **0.391** | **0.262** | 0.261 | 0.374 | **+0.115 [+0.108, +0.122]** | +0.011 [+0.000, +0.022] | −0.055 [−0.070, −0.041] |
| GraphSAGE + degree | 0.276 | 0.218 | 0.250 | **0.430** | (reference) | (reference) | (reference) |

This is the most important baseline result so far, and it changes the story:

- **On all links, the kNN heuristics beat every trained model by a wide margin** (+0.11 MRR). "Papers
  cited by the papers most similar to mine" is a very strong predictor of a new paper's references.
- **On cross-group links it is close.** The heuristics edge out GraphSAGE + degree on MRR
  (+0.011, p ≈ 0.03–0.05), but GraphSAGE + degree finds clearly more cross links in its top 50
  (R@50 0.430 vs 0.374).
- **Why the GNN loses:** a query has no edges, so GraphSAGE embeds it from its own text alone, and
  its decoder compares two separately computed node vectors. The heuristics score the *pair*: how
  many of the query's text neighbors are linked to this candidate, and how selective those
  neighbors are. Mean aggregation keeps the topic of a neighborhood but not the identity of its
  members, so two on-topic candidates with the same profile get similar embeddings even if only
  one is cited by the query's neighbors. Giving the query pseudo-edges helps only a little (see
  [kNN query edges](#graphsage-with-text-knn-query-edges)).
- Global PageRank is weak (0.05 MRR), below simple in-degree (0.09).

### GAT: negative result

GAT is reported as a negative result. Four settings were tried on the 8k build: the default,
`--lr 3e-4`, 1 head without dropout, and 8 heads. All were far below GraphSAGE: the best reached
0.183 test MRR on all links, against 0.304 for GraphSAGE + degree. The failure has two forms:

- **With dropout, GAT barely fits:** the training loss stays at 0.55–0.57, against 0.27 for
  GraphSAGE + degree.
- **Without dropout, it overfits:** the loss falls to 0.18, but validation MRR stays at 0.24,
  against 0.39.

A likely cause is that the attention is computed from 770-d inputs (standardized SciBERT plus age and degree) with no
self/root term. GraphSAGE keeps a separate root weight, so a paper's own features always pass
through. Because GAT lost every 8k comparison, it was not run at 50k. Fixing it (an input
projection, a skip term, moderate attention dropout) is left as future work.

### Ablations

GraphSAGE + degree at 50k, changing one setting at a time, 3 seeds each (`--direction directed`,
`--direction reverse`, `--no-age`, and the earlier runs without `--degree`). Test 2023–24, full
ranking; Δ is the paired bootstrap difference against the default (95% CI). Saved in
`runs/compare_50k_ablations.json`; figure `figures/ablations`.

| variant | MRR (all) | R@50 (all) | MRR (cross) | R@50 (cross) | Δ MRR all | Δ MRR cross | Δ R@50 cross |
|---|---|---|---|---|---|---|---|
| **default** (undirected, age, degree) | **0.276** | **0.218** | **0.250** | **0.430** | (reference) | (reference) | (reference) |
| directed edges (a paper aggregates the papers citing it) | 0.234 | 0.187 | 0.233 | 0.408 | −0.043 [−0.046, −0.039] | −0.017 [−0.022, −0.012] | −0.022 [−0.029, −0.015] |
| reversed edges (a paper aggregates its references) | 0.219 | 0.179 | 0.229 | 0.395 | −0.057 [−0.061, −0.053] | −0.021 [−0.028, −0.014] | −0.035 [−0.043, −0.027] |
| no age feature | 0.251 | 0.210 | 0.234 | 0.426 | −0.026 [−0.029, −0.022] | −0.016 [−0.021, −0.010] | −0.003 [−0.008, +0.002] |
| no degree feature | 0.245 | 0.197 | 0.246 | 0.415 | −0.031 [−0.034, −0.028] | −0.004 [−0.009, +0.002] | −0.015 [−0.021, −0.009] |

- **Every component helps on all links** (all p < 0.001), so the default stays.
- **Both directions matter.** A candidate's embedding needs both the papers it cites (its topic)
  and the papers citing it (its audience). Dropping either costs 0.04–0.06 MRR, more than any
  feature.
- **Age and degree mainly help the top of the ranking.** Removing them lowers MRR, but cross-group
  R@50 barely moves without age, and the cross MRR change without degree is not significant.

### GraphSAGE with text-kNN query edges

`--query-knn k` gives every paper of the target year k incoming edges from its k SciBERT-nearest
papers in G_{y-1}, in training and evaluation alike. The edges point only into the new papers, so
candidate embeddings are unchanged and no target-year citation is used (tested in
`tests/test_models.py`). With 2 layers, the query then sees its text neighbors and their
references, which is the signal the kNN heuristics use.

k was chosen on validation with seed 0 (val MRR all / cross: k = 10: 0.303 / 0.252, k = 30:
0.309 / 0.294, **k = 100: 0.320 / 0.308**, k = 200: 0.287 / 0.292), then k = 100 was run with 3
seeds. Test 2023–24, full ranking, paired against GraphSAGE + degree (`runs/compare_50k_query_knn.json`):

| model | seeds | MRR (all) | R@50 (all) | MRR (cross) | R@50 (cross) | Δ MRR all | Δ MRR cross | Δ R@50 cross |
|---|---|---|---|---|---|---|---|---|
| GraphSAGE + degree | 3 | 0.276 | 0.218 | 0.250 | 0.430 | (reference) | (reference) | (reference) |
| + kNN query edges, k = 10 | 1 | 0.275 | 0.222 | 0.240 | 0.419 | −0.001 [−0.006, +0.003] | −0.009 [−0.017, −0.002] | −0.010 [−0.018, −0.003] |
| + kNN query edges, k = 30 | 1 | 0.275 | 0.224 | 0.251 | 0.421 | −0.001 [−0.006, +0.004] | +0.002 [−0.006, +0.009] | −0.009 [−0.017, −0.001] |
| **+ kNN query edges, k = 100** | 3 | **0.293** | **0.229** | **0.254** | **0.442** | **+0.017 [+0.013, +0.020]** | +0.005 [−0.001, +0.010] | **+0.013 [+0.006, +0.019]** |
| + kNN query edges, k = 200 | 1 | 0.273 | 0.194 | 0.254 | 0.405 | −0.004 [−0.009, +0.001] | +0.005 [−0.004, +0.013] | −0.024 [−0.032, −0.017] |
| Adamic-Adar (text kNN, k = 100) | — | 0.391 | 0.262 | 0.261 | 0.374 | +0.115 | +0.011 | −0.055 |

- **With enough neighbors it helps.** At k = 100, GraphSAGE + degree + kNN query edges is the best
  trained model: +0.017 MRR on all links and +0.013 cross R@50 (both p < 0.001). Its cross R@50
  (0.442) is the best of every method, 0.068 above Adamic-Adar. Cross MRR is not significantly
  different from GraphSAGE + degree (p = 0.13) or from Adamic-Adar (p = 0.25).
- **Few neighbors do nothing,** and k = 200 is worse (the k = 200 run stopped early after 10
  epochs).
- **It closes only about 15% of the gap on all links:** Adamic-Adar is still 0.098 MRR ahead. Mean
  aggregation keeps the topic of the neighbors' references but not which papers they are, so the
  decoder still cannot count overlaps. Closing the gap needs pair-aware scoring: a decoder that
  sees the common-neighbor overlap of the query and the candidate (as in SEAL, NCN or BUDDY), or a
  learned mix of the GNN and Adamic-Adar scores.
- **The two are complementary.** Per test query, GraphSAGE + degree beats Adamic-Adar on 38% of
  queries (all links) and on 57% of cross-group queries. On the cross-group queries where
  Adamic-Adar is nearly blind (MRR < 0.05, half of them), the GNN averages 0.051 against 0.006.

## Figures and graph exports

```bash
pip install matplotlib                                 # only needed for figures
python scripts/make_figures.py                         # -> figures/*.pdf and *.png
python scripts/export_graph.py --top 400 --english --name top400   # -> figures/graph/top400.graphml + CSVs
```

**Clean view (`src/data/viz.py`).** Models train on the raw graph, and its node order is fixed by
the splits. Figures and graph-drawing tools use a separate cleaned view, with these changes on the
50k build:

- **Duplicate versions merged:** 57 papers. A merge requires the same normalized title AND (the
  same abstract OR one version is a preprint), with years at most 3 apart. Edges are re-pointed to
  the journal version, else the earliest.
- **Generic titles are not merged.** These are really different works: the annual "GenBank" and
  "Database resources of the NCBI" papers (7 and 8 copies), or two unrelated papers both titled
  "Deep learning".
- **Notices dropped:** 2 records (corrections, errata, retractions, addenda, comments).
- **Largest component only:** 96.2% of papers are in one connected component. The next largest
  has 10 papers, and 1,660 papers have no in-dataset edges at all.
- **Readable labels:** ALL-CAPS titles are re-cased (102 papers) and long titles are truncated. A
  language filter is optional; 99.7% of papers are English.

Result: 48,065 papers and 446,244 edges, 3.0% of which cross groups. `export_graph.py` writes
GraphML (Gephi, Cytoscape, yEd, networkx) and node and edge CSVs with year, group,
field/subfield/topic, in-degree, out-degree and `merged_from`. `--top N` keeps the N most-cited
papers, split evenly between groups, within their connected core.

**Figures (`scripts/make_figures.py`).** Every figure is drawn from data on disk. Blue is ML,
orange is comp-bio and aqua is cross-group (the first three validated categorical colors, which
are colorblind-safe as a set). Every chart has one y-axis.

| file | shows |
|---|---|
| `dataset` | citation edges per citing year, and the cross-group share (0.6% in 2015 → 4.1% in 2024) |
| `degree` | in-degree CCDF per group (heavy-tailed; ML has the larger hubs: Adam 2,326, AlexNet 2,178) |
| `network` | the 400 most-cited papers (374 in the connected core) and their citations, cross-group in aqua |
| `linkpred` | test MRR with 95% CIs for every baseline, heuristic and model, all vs cross links |
| `ablations` | GraphSAGE + degree against its direction, age and degree ablations |

## Open tasks

**Picking up the project? Read [HANDOFF.md](HANDOFF.md)** for the branches, setup, step-by-step
plans and known traps.

| task | notes | owner |
|---|---|---|
| Rebase the agent branch | Rebase `milestone-3-research-agent` onto `main` (README conflicts only; see [HANDOFF.md §4.1](HANDOFF.md#41-rebase-the-agent-branch-about-20-min)). | open |
| GAT retry (optional) | Add a root/skip term, a GATv2 option and a separate attention dropout, then run at 50k with `--degree --query-knn 100` (see [HANDOFF.md §4.2](HANDOFF.md#42-gat-retry-optional-about-152-h-12-on-one-l4)). | open |
| Research agent (proposal §4) | On `milestone-3-research-agent`; first results done. Next: fix `gnn_scorer` to keep `query_knn`, add Adamic-Adar and GNN + Adamic-Adar scorers, stronger adaptivity, agent figure (see [HANDOFF.md §4.3](HANDOFF.md#43-research-agent-milestone-3-about-36-h)). | open |
| Write-up | Five figures ready in `figures/`; the agent figure is missing (see [HANDOFF.md §4.4](HANDOFF.md#44-write-up)). | open |
| Release processed data | The 50k build and all runs can be downloaded from public links (see [Run](#run)). A permanent, citable release (Hugging Face or Zenodo), as promised in the proposal, is still to do. | open |
| Pair-aware scoring (tabled) | Query kNN edges (k = 100) add +0.017 MRR but close only about 15% of the gap to the heuristics (see [kNN query edges](#graphsage-with-text-knn-query-edges)). A decoder that sees the query–candidate common-neighbor overlap (NCN-style) is the real fix. | tabled |
