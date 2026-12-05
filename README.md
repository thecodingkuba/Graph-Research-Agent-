# Graph-Guided Scientific Discovery Agent

CS224W project: *Learning to Explore Academic Citation Networks*. The question: can graph neural
networks help a research agent identify emerging cross-disciplinary connections more efficiently
than text retrieval or classic graph heuristics?

**Status: Milestone 2 in progress.** Done: the data pipeline (OpenAlex papers and citations →
SciBERT node features → PyTorch Geometric graph), the temporal link-prediction splits and their
evaluation, the 50k-paper build, and GraphSAGE / GAT / text-only models compared over 3 seeds with
paired tests. On 50k papers, GraphSAGE with an in-degree feature beats both SciBERT cosine and the
text-only model, including on cross-group links. **Milestone 3 (research agent) has started:** a
budgeted exploration agent guided by the GNN finds 12× more cross-disciplinary connections per
inspected paper than semantic top-K. See [Results so far](#results-so-far),
[Research agent](#research-agent-milestone-3-in-progress) and [Open tasks](#open-tasks).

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

## Research agent (Milestone 3, in progress)

```bash
python scripts/run_agent.py --data-dir data/processed_50k --gnn-runs 'runs/sage_deg_s*' --hybrid 0.5 \
    --out runs/agent_cross_test.json          # tunes on 2022, reports 2023-24; about 7 min on an M2 Pro
python scripts/run_agent.py --help            # --mode all, budgets, grids, fixed --beta/--gamma/--delta
```

**Simulation (`src/agent/explore.py`).** One episode is one research query: a paper q from the
target year y. The agent sees q's text and the snapshot G_{y-1}, never q's references. Reading
("inspecting") a paper reveals whether q cites it, and that hit or miss is the agent's only
evidence. In `cross` mode (the default) the agent may inspect only papers from the other group, so
every hit is a cross-disciplinary connection that appeared in year y. Each step inspects the
uninspected paper with the highest

    score(v) = base(v) + β·mean_hits sim(h, v) − γ·mean_misses sim(m, v) + δ·[v is a G_{y-1} neighbor of a hit]

Here `base` is the scorer: SciBERT cosine, the trained link predictor (`src/agent/scorers.py`, which
loads `runs/<name>/`), or a hybrid z(GNN) + w·z(text). All terms are z-scored over the pool.
Similarity is computed in the scorer's space; for the GNN, that is the decoder's candidate
projection.

- **Static ranking** (semantic top-K, static GNN) is the same loop with β = γ = δ = 0.
- **Adaptive agents** have β, γ, δ tuned on 2022 (a grid on 500 queries) separately for each
  scorer, then frozen for the test years.
- **Budgets.** Decisions do not depend on the budget, so one 20-step episode gives budgets 5, 10,
  15 and 20 as prefixes.
- **Metric.** The key metric is **eff@b = connections found / b** (per inspected paper), along
  with recall@b and success@b (at least one connection found). Strategies are compared with the
  paired bootstrap over queries. GNN strategies are averaged over the 3 GraphSAGE + degree seeds.

**First results** (test 2023–24, cross mode, 2,106 queries)

| strategy | eff@5 | eff@10 | eff@15 | eff@20 | success@20 |
|---|---|---|---|---|---|
| random | 0.0002 | 0.0003 | 0.0003 | 0.0002 | 0.4% |
| semantic top-K | 0.0079 | 0.0051 | 0.0043 | 0.0037 | 6.5% |
| adaptive text (γ = 0.25, δ = 2) | 0.0101 | 0.0075 | 0.0064 | 0.0056 | 7.3% |
| static GNN | 0.0934 | 0.0626 | 0.0481 | 0.0398 | 52.3% |
| static hybrid (w = 0.5) | 0.0826 | 0.0578 | 0.0449 | 0.0374 | 49.5% |
| **adaptive GNN (β = 0.5)** | **0.0952** | **0.0638** | **0.0494** | **0.0408** | 52.3% |

- **The GNN is what makes cross-disciplinary discovery work.** Static GNN ranking finds 12× more
  connections per inspected paper than semantic top-K at budget 5 (paired Δ +0.086 [+0.080,
  +0.092]), and it finds at least one connection within 20 papers for 52% of queries, against 6.5%.
- **Adaptivity helps, but only a little.** Adaptive GNN beats static GNN at every budget, and the
  difference is significant (eff@5 +0.0018 [+0.0006, +0.0031], p = 0.003), but it is only about
  2% relative. Feedback can only act after the first hit, so success@20 is unchanged. The
  proposal's hypothesis of a *significantly better* adaptive agent is so far supported only in the
  statistical sense.
- **Adding text hurts on cross links.** The hybrid is worse than the GNN alone, as expected from
  cosine's weak cross-link performance.
- **The tuned settings differ by scorer.** For text, the citation frontier (δ) is what helps. For
  the GNN, tuning chose relevance feedback in its own space (β) and no frontier.
- **There is room for more.** About 55% of cross queries have at least 2 cross targets, and in about
  half of those a target is a direct G_{y-1} neighbor of another. So better use of the first hit is
  where any adaptive gain must come from.

## Open tasks

| task | notes | owner |
|---|---|---|
| Graph heuristic baselines | PageRank and common neighbors / Adamic-Adar, added in `src/eval/baselines.py` as score-function factories. A new paper has no edges, so define its neighborhood through its k text-nearest papers in G_{y-1}. | open |
| Research agent (proposal §4) | Simulation, strategies, tuning and first results are done (see [Research agent](#research-agent-milestone-3-in-progress)). Next: run `--mode all`; try stronger uses of a hit, such as scoring candidates by the link predictor *from* the hit, a larger δ grid, or a hard frontier; check per-year stability; and try "updating the link predictor with additional historical outcomes" (proposal, if time permits). | in progress |
| GAT | Four settings were tried on 8k (see the screening table), and none works. With dropout the training loss stays high (0.55–0.57, against 0.27 for GraphSAGE + degree). Without dropout (1 head) it falls to 0.18, but validation MRR stays at 0.24 against 0.39, so the model overfits instead of generalizing. Next: a linear input projection before `GATConv`, a root/skip term like SAGE's, and moderate attention dropout. | open |
| GNN ablations | `--direction directed/reverse` and `--no-age` for GraphSAGE + degree at 50k, with 3 seeds and `scripts/compare.py`. | open |
| Release processed data | The 50k build can be downloaded from a public link (see [Run](#run)). The 50k and 8k screening runs (`runs/`) are in a private bucket on the CS 229 Google Cloud project. A permanent, citable release (Hugging Face or Zenodo), as promised in the proposal, is still to do. | open |
