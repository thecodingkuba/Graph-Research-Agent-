# Graph-Guided Scientific Discovery Agent

CS224W project: *Learning to Explore Academic Citation Networks*. The question: can graph neural
networks help a research agent identify emerging cross-disciplinary connections more efficiently
than text retrieval or classic graph heuristics?

**Status: Milestone 2 in progress.** Done: the data pipeline (OpenAlex papers and citations →
SciBERT node features → PyTorch Geometric graph), the temporal link-prediction splits and their
evaluation, and a first round of GraphSAGE / GAT / text-only models. See
[Results so far](#results-so-far) and [Open tasks](#open-tasks).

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
- **Scale.** The default build targets about 8k papers, below the proposal's 50–100k. Increase
  `--per-year` to scale up. Cost grows linearly, and an API key is recommended beyond roughly 50k
  papers.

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
python scripts/train.py --help                   # direction, age feature, sizes, negatives, ...
```

- **Encoder** (`src/models/gnn.py`): 2-layer `sage` (mean aggregation), `gat` or `mlp`. The
  input is standardized SciBERT plus the paper's age relative to the target year (`--no-age`
  drops the age). Edges are undirected by default (`--direction`).
- **Decoder:** `mlp` is σ(MLP([z_u ‖ z_v])) with one hidden layer, as in the proposal. Its first
  layer is split so full ranking stays cheap. `dot` is the alternative.
- **Training** (`src/models/train.py`): each step takes a minibatch of one training year's
  positives. The encoder runs full-batch on that year's snapshot, so queries never see their own
  edges (a test checks this). Each positive gets 5 fresh negatives, half from the other group.
  The loss is BCE. The best epoch is chosen by validation MRR, with early stopping (patience 5).
- **Outputs:** `runs/<name>/` (gitignored) holds `config.json`, `history.json`, `results.json`
  (val/test, full and sampled, with CIs) and `model.pt`.

### Results so far

Single seed, default 8k build. Test 2023–24, full ranking. Brackets are 95% bootstrap CIs.

| model | MRR (all) | R@50 (all) | MRR (cross) | R@50 (cross) |
|---|---|---|---|---|
| in-degree | 0.119 | 0.087 | 0.154 | 0.394 |
| SciBERT cosine | **0.333** | 0.201 | 0.039 | 0.070 |
| text-only MLP | 0.236 [0.220, 0.252] | 0.233 | **0.330** [0.293, 0.368] | 0.504 |
| GraphSAGE | 0.268 [0.252, 0.284] | **0.259** | 0.324 [0.288, 0.365] | **0.508** |
| GAT | 0.150 | 0.196 | 0.194 | 0.378 |

How to read these:

- Training a link predictor is what makes cross-group links findable: MRR rises from 0.04
  (cosine) to 0.33. GraphSAGE is no better than the text-only MLP on cross links.
- On all links, GraphSAGE leads the MLP slightly, but the CIs touch.
- GAT is undertrained: its loss plateaus near 0.59, against about 0.30 for the others. It is not
  yet a fair comparison.

Suspected reasons and planned fixes:

- Mean aggregation cannot count citations, though in-degree is a strong signal. Planned fix: a
  snapshot in-degree feature or sum aggregation.
- At 8k the graph is thin: each paper keeps about 9 of its ~51 references.
- Each model has a single seed. Planned fix: several seeds and a paired bootstrap over queries.

## Open tasks

| task | notes | owner |
|---|---|---|
| Finish the 50k build | Collection is done (`data/raw_50k`). SciBERT has about 3 h left on CPU and resumes: `python scripts/build_dataset.py --per-year 2500 --raw-dir data/raw_50k --out-dir data/processed_50k`, then `python scripts/build_splits.py --data-dir data/processed_50k`. Best run on a GPU or Apple Silicon machine. | open |
| Graph heuristic baselines | PageRank and common neighbors / Adamic-Adar, added in `src/eval/baselines.py` as score-function factories. A new paper has no edges, so define its neighborhood through its k text-nearest papers in G_{y-1}. | open |
| Research agent (proposal §4) | Greedy, budgeted frontier exploration (budgets 5/10/15/20) compared with random, semantic top-K and static ranking. Write it against the `score_fn` interface (`src/eval/metrics.py`) so any model plugs in; SciBERT cosine works as a stand-in. First define the metric precisely: future cross-group links recovered per paper read. | open |
| GAT tuning | Sweep `--lr`, `--heads`, `--dropout` and `--hidden` with `scripts/train.py`. | open |
| GNN improvements | In-degree feature or sum aggregation, multiple seeds, a paired comparison, and the direction / age ablations. | Claude + David L. |
| Release processed data | Upload `data/processed*` and the splits (Hugging Face or Zenodo), as promised in the proposal. | open |
