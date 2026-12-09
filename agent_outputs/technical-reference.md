# Technical reference for the graph-guided research agent

[Architecture and evaluation plan](plan.md)

**Evidence key.** The split counts and checkpoint tables below come from the project archives. The tensor operations follow checkout `dc6f1ae`. The research runner and PPO trainer implement sections E and F. The larger multi-seed experiment and human judgments remain proposed. A validation or test score in the tables always belongs to the citation task.

## A. Exact data entering an update

The archived build contains **50,000 nodes, 447,358 directed edges**, and 2,491,584 references dropped because their endpoints are outside the corpus. It used 2,500 works per group per year, frozen SciBERT embedding batches of 128, maximum token length 512 and shards of 1,024 papers. The 768-D features are the mean final hidden state over non-padding tokens. Corpus-wide citation rank affects selection. Snapshot in-degree is computed separately from visible edges.

| Phase | Year | Earlier candidates | Visible edges | Eligible queries | Positive citations | Cross positives | Cross queries |
|---|---:|---:|---:|---:|---:|---:|---:|
| train | 2016 | 5,000 | 1,884 | 2,801 | 6,875 | 76 | 62 |
| train | 2017 | 10,000 | 11,133 | 3,956 | 16,693 | 201 | 125 |
| train | 2018 | 15,000 | 31,592 | 4,485 | 28,851 | 553 | 274 |
| train | 2019 | 20,000 | 64,102 | 4,657 | 38,498 | 949 | 446 |
| train | 2020 | 25,000 | 105,945 | 4,721 | 46,095 | 1,111 | 530 |
| train | 2021 | 30,000 | 156,958 | 4,809 | 57,574 | 1,748 | 775 |
| val | 2022 | 35,000 | 218,815 | 4,890 | 64,557 | 1,931 | 794 |
| test | 2023 | 40,000 | 287,483 | 4,844 | 67,656 | 2,572 | 942 |
| test | 2024 | 45,000 | 361,789 | 4,907 | 78,932 | 3,373 | 1,164 |

One complete training epoch therefore consumes **194,586 positive pairs**, **972,930 sampled pairs**, and **194 Adam updates**. The step count is the sum of the six per-year batch ceilings.

A query is included only if it has at least one eligible positive. The original feature table stays globally indexed at 50,000 rows. Snapshot masking restricts edges and ranking pools. The snapshot edge counts above are directed citation edges before message-passing symmetrization or text-neighbor insertion.

## B. Numerical forward and backward pass

**Reference configuration.** Archived `sage_deg_knn100_s0`: CUDA, two mean GraphSAGE layers, undirected historical edges, incoming text-kNN edges with k=100, width 256, degree and age enabled. Fixed split seed 0. Adam learning rate 0.001, coupled weight decay 0.00001, batch size 1,024 positives, five negatives each, dropout 0.2, maximum 50 epochs, validation every epoch, patience five evaluations. The optimizer call inherits PyTorch Adam defaults for betas (0.9, 0.999) and epsilon (1e−8). No scheduler or clipping step appears in the loop.

```text
Year y: x [50000,768] ── standardize, append age and degree ── H0 [50000,770]
        historical edges → symmetrize → optionally append older-paper → query edges
                                        │
                        dropout → GraphSAGE(770,256) → ReLU
                                        ↓
                        dropout → GraphSAGE(256,256) → Z [50000,256]
                                        │
        B source/positive pairs ────────┼────── 5B source/sampled pairs
        decode aligned pairs           │       use identical decoder weights
        logits [B]                     │       logits [5B]
                   mean softplus(−positive) + mean softplus(sampled)
                                        ↓
                              backward → Adam step
```

For paper i, concatenate (xᵢ−μ)/max(σ,10⁻⁶), max(0,y−yearᵢ)/10, and log(1+in_degreeᵢ)/4. Compute μ and sample standard deviation per feature over papers through 2021. Degree uses historical **directed** edges before symmetrization or pseudo-edges. In 2024 there are 5,000 target papers and 45,000 earlier candidates. The k=100 variant adds exactly 500,000 incoming text edges. A paper's true target-year citations never enter the encoder for that year's task.

| Model | Actual per-layer operation | Trainable parameters with age / with age + degree |
|---|---|---:|
| MLP | Linear D→256, ReLU, linear 256→256 | 394,497 / 394,753 |
| GraphSAGE | Independent root transform plus transformed mean incoming neighbor vector and bias, twice | 656,897 / 657,409 |
| GAT | Layer 1 concatenates 4 attention heads × 64 channels. Layer 2 uses 1 × 256. Incoming neighbors including self compete in each head's softmax. | 395,521 / 395,777 |

Counts include the shared MLP decoder. Verified by instantiating the repository models. For GraphSAGE with D=770 the first layer has 394,496 parameters, the second 131,328, and the decoder 131,585. kNN changes connectivity and compute cost while preserving parameter count. Both encoder layers receive feature dropout before transformation. GAT additionally drops normalized attention coefficients. The decoder computes hidden = ReLU(Wsrc·zᵤ + bsrc + Wdst·zᵥ) and logit = wᵀ·dropout(hidden) + b. Wsrc and Wdst are each 256×256. Evaluation disables dropout. For dot-decoder ablations the score is zᵤᵀzᵥ and the decoder adds zero parameters.

**Algorithm 1 · archived training logic**

```text
Construct the model. Inside train(), set torch.manual_seed(seed) and seed a CPU generator.
Cache one edge list, directed in-degree vector and eligible candidate pools per year.
For epoch = 1…50:
    Shuffle positive edge IDs independently inside each of the six training years.
    Cut each year's permutation into batches of at most 1,024. Shuffle the batch order.
    For each batch from year y:
        Gather u[B], v[B]. Draw neg[B,5] with replacement from the entire eligible pool.
        For each known query group with an available opposite-group pool:
            Overwrite the first round(5 × 0.5) = 2 columns with opposite-group draws.
        Recompute Z for the whole year graph using current weights and dropout.
        Decode (u,v) and (repeat_each(u,5), flatten(neg)).
        L = sum softplus(−positive_logit)/B + sum softplus(negative_logit)/(5B).
        Clear gradients, backpropagate L, take one Adam update.
    Rank the complete 2022 candidate pool. Save weights only on strictly higher all-query MRR.
    Stop after five consecutive evaluations without improvement. Restore the best state.
```

With 1,024 positives a full batch scores 1,024 positive and 5,120 sampled pairs. Each class contributes one mean to the loss. At zero logits the loss is 2·ln(2) = **1.386294**, a useful unit-test target. Duplicates and accidental positives in online draws are possible. The three unrestricted columns can also be cross-group. In contrast, the saved split contains 100 distinct evaluation negatives per query, explicitly excluding positives, with 50 per group stratum when available. Headline full ranking uses every eligible candidate.

**Replication issue.** In [the entry point](../scripts/train.py), model construction precedes the manual seed inside [train()](../src/models/train.py). The run seed controls minibatch order, sampled negatives and training-time randomness, but does not by itself reconstruct initial weights. Use the archived checkpoint for replication. For a new controlled fit, seed before model construction as well, pin package versions/device and record an initial-state hash. Label that as a revised protocol. The archived model file is the restored validation-best state. It does not carry optimizer state for exact mid-training continuation.

## C. Archived checkpoints and how to reproduce the comparison

| Archived run | Changes from reference recipe | Nodes | Parameter count | Best epoch | Stopped | Best val MRR | Full test MRR |
|---|---|---:|---:|---:|---:|---:|---:|
| `mlp_deg_s0` | encoder=mlp, query_knn=0 | 50,000 | 394,753 | 12 | 17 | 0.2570 | 0.2112 |
| `mlp_deg_s1` | encoder=mlp, query_knn=0 | 50,000 | 394,753 | 12 | 17 | 0.2645 | 0.2239 |
| `mlp_deg_s2` | encoder=mlp, query_knn=0 | 50,000 | 394,753 | 19 | 24 | 0.2683 | 0.2269 |
| `mlp_s0` | encoder=mlp, degree=False, query_knn=0 | 50,000 | 394,497 | 15 | 20 | 0.2343 | 0.1874 |
| `mlp_s1` | encoder=mlp, degree=False, query_knn=0 | 50,000 | 394,497 | 27 | 32 | 0.2527 | 0.2009 |
| `mlp_s2` | encoder=mlp, degree=False, query_knn=0 | 50,000 | 394,497 | 17 | 22 | 0.2335 | 0.1839 |
| `s8k_gat_deg` | encoder=gat, query_knn=0 | 8,000 | 395,777 | 24 | 29 | 0.2338 | 0.1456 |
| `s8k_gat_deg_h1_do0` | encoder=gat, heads=1, dropout=0.0, query_knn=0 | 8,000 | 395,777 | 42 | 47 | 0.2415 | 0.1590 |
| `s8k_gat_deg_h8` | encoder=gat, heads=8, query_knn=0 | 8,000 | 395,777 | 38 | 43 | 0.2643 | 0.1829 |
| `s8k_gat_deg_lr3e-4` | encoder=gat, lr=0.0003, query_knn=0 | 8,000 | 395,777 | 22 | 27 | 0.2074 | 0.1225 |
| `s8k_mlp` | encoder=mlp, degree=False, query_knn=0 | 8,000 | 394,497 | 16 | 21 | 0.3413 | 0.2472 |
| `s8k_mlp_deg` | encoder=mlp, query_knn=0 | 8,000 | 394,753 | 40 | 45 | 0.3711 | 0.2714 |
| `s8k_sage` | degree=False, query_knn=0 | 8,000 | 656,897 | 26 | 31 | 0.3763 | 0.2822 |
| `s8k_sage_deg` | query_knn=0 | 8,000 | 657,409 | 30 | 35 | 0.3879 | 0.3039 |
| `s8k_sage_deg_max` | aggr=max, query_knn=0 | 8,000 | 657,409 | 11 | 16 | 0.3255 | 0.2583 |
| `s8k_sage_deg_sum` | aggr=sum, query_knn=0 | 8,000 | 657,409 | 11 | 16 | 0.2924 | 0.2300 |
| `sage_deg_directed_s0` | direction=directed, query_knn=0 | 50,000 | 657,409 | 27 | 32 | 0.2925 | 0.2591 |
| `sage_deg_directed_s1` | direction=directed, query_knn=0 | 50,000 | 657,409 | 17 | 22 | 0.2743 | 0.2239 |
| `sage_deg_directed_s2` | direction=directed, query_knn=0 | 50,000 | 657,409 | 5 | 10 | 0.2373 | 0.2185 |
| `sage_deg_knn100_s0` | Reference | 50,000 | 657,409 | 27 | 32 | 0.3197 | 0.2900 |
| `sage_deg_knn100_s1` | Reference | 50,000 | 657,409 | 19 | 24 | 0.3074 | 0.2889 |
| `sage_deg_knn100_s2` | Reference | 50,000 | 657,409 | 25 | 30 | 0.3284 | 0.3005 |
| `sage_deg_knn10_s0` | query_knn=10 | 50,000 | 657,409 | 12 | 17 | 0.3033 | 0.2750 |
| `sage_deg_knn200_s0` | query_knn=200 | 50,000 | 657,409 | 5 | 10 | 0.2874 | 0.2727 |
| `sage_deg_knn30_s0` | query_knn=30 | 50,000 | 657,409 | 14 | 19 | 0.3088 | 0.2752 |
| `sage_deg_noage_s0` | no_age=True, query_knn=0 | 50,000 | 656,897 | 20 | 25 | 0.3060 | 0.2526 |
| `sage_deg_noage_s1` | no_age=True, query_knn=0 | 50,000 | 656,897 | 13 | 18 | 0.2878 | 0.2438 |
| `sage_deg_noage_s2` | no_age=True, query_knn=0 | 50,000 | 656,897 | 19 | 24 | 0.2968 | 0.2558 |
| `sage_deg_reverse_s0` | direction=reverse, query_knn=0 | 50,000 | 657,409 | 12 | 17 | 0.2537 | 0.2187 |
| `sage_deg_reverse_s1` | direction=reverse, query_knn=0 | 50,000 | 657,409 | 19 | 24 | 0.2583 | 0.2143 |
| `sage_deg_reverse_s2` | direction=reverse, query_knn=0 | 50,000 | 657,409 | 19 | 24 | 0.2685 | 0.2247 |
| `sage_deg_s0` | query_knn=0 | 50,000 | 657,409 | 14 | 19 | 0.3120 | 0.2800 |
| `sage_deg_s1` | query_knn=0 | 50,000 | 657,409 | 13 | 18 | 0.3097 | 0.2802 |
| `sage_deg_s2` | query_knn=0 | 50,000 | 657,409 | 12 | 17 | 0.2922 | 0.2689 |
| `sage_s0` | degree=False, query_knn=0 | 50,000 | 656,897 | 26 | 31 | 0.3076 | 0.2553 |
| `sage_s1` | degree=False, query_knn=0 | 50,000 | 656,897 | 4 | 9 | 0.2601 | 0.2286 |
| `sage_s2` | degree=False, query_knn=0 | 50,000 | 656,897 | 19 | 24 | 0.2932 | 0.2518 |

For each run, best epoch is the first maximum of all-query validation MRR in history.json. “Stopped” is the last logged epoch. Test MRR uses results.json → test_full → all → mrr on the restored checkpoint. The GAT screen used the 8k corpus. Use the 50k rows for matched MLP/GraphSAGE comparisons. The dot decoder is a supported alternative in the model code. The table reports the archived fits.

Archive provenance: [50k data and split manifest](https://storage.googleapis.com/cs224w-graph-agent-public-d64a5a/processed_50k.tgz) and [training configs, histories and checkpoints](https://storage.googleapis.com/cs224w-graph-agent-public-d64a5a/runs_50k.tgz). SHA-256 of the downloaded archives, in the same order:

```text
0edbd2d422a5bf058b0460228e91de248b9dfce8d067c1b3b486091335f5961e
aa85bfc669f4b8d4ad3b9959efb0165bef1524257d704d59ff03af28595f488b
```

To launch a comparable fresh fit after unpacking the data at the documented location, give it a new output name. To vet an archived fit without training, compare config.json, history.json, results.json and the parameter tensors in model.pt from the same run directory.

```sh
python scripts/train.py --data-dir data/processed_50k --name vet_sage_deg_knn100_s0 \
  --encoder sage --decoder mlp --direction undirected --degree --query-knn 100 \
  --aggr mean --hidden 256 --layers 2 --dropout 0.2 --epochs 50 --lr 0.001 \
  --weight-decay 0.00001 --batch-size 1024 --num-neg 5 --neg-cross-frac 0.5 \
  --patience 5 --seed 0 --no-baselines
```

## D. Classical retrieval scorers

There is no gradient update for random scores, degree, cosine, common neighbors, Adamic–Adar or PageRank. For global PageRank use directed citing→cited edges, α=0.85, uniform restart and 50 iterations. Personalized PageRank walks the undirected snapshot with α=0.85 for 30 iterations and restarts uniformly at the text seeds. At each iteration set p′ = α(Pᵀp + dangling_mass·r) + (1−α)r. Here r is the restart distribution. k=100 was selected for repo kNN heuristics. [Implementation](../src/eval/baselines.py)

## E. Research-query agent · reading loop

**Training boundary.** Load the frozen paper encoder and SciBERT. Run both in inference mode. The planner, abstract reader and writer perform inference. Version one makes **zero optimizer steps** during a research session. Exact provider model revisions for those language-model roles remain an implementation choice. Pin model IDs, prompts, decoding parameters and token counter before collecting comparative results. An unpinned prompt change creates a different experiment.

**Algorithm 3 · select the next evidence-bearing paper**

```text
User input: query string
Internal state: eligible corpus, frozen text vectors X, graph vectors Z, budget ledger
Normalize X and Z independently by row. Encode the original question in text space.
Start with five eligible text anchors, an empty read set and an empty evidence store.
Until stop:
    Assemble up to four ranked routes permitted by the arm:
        top 50 by original-question cosine in X
        top 50 by current gap cosine in X, if adaptive and distinct
        top 50 one-hop neighbors by distinct adjacent anchor count
        top 50 by maximum cosine to a current anchor in Z
    Exclude ineligible, missing-abstract and read IDs before taking each top 50.
    Union candidates by OpenAlex ID. Add 1/(60 + rank) per route containing the ID.
    Select the largest fused score; break ties by canonical ID.
    Read one abstract, validate its quoted spans, commit evidence and budget.
    In adaptive arms update the gap and retain evidence-bearing anchors.
    In fixed arms take the next item in the initial fused ordering.
Synthesize using only evidence IDs with validated source spans.
```

For the DeepWalk arm, use the undirected cutoff snapshot, 10 uniform walks per nonisolated node, up to 40 visits per walk, a five-position context window and 256-dimensional skip-gram center vectors. Normalize the vectors for cosine retrieval. For the GNN use the branch scorer’s candidate projection (decoder.dst(Z)) as the graph-retrieval representation for an MLP decoder. Normalize it once per corpus snapshot. Fix the snapshot evaluation year to cutoff+1 for age features and include all eligible historical paper edges. Do not create a graph node for the human query. Example fusion: paper A at ranks 1 and 10 gets 1/61+1/70 = **0.03068**. Paper B at rank 2 on only one route gets 1/62 = **0.01613**. The graph arms can elevate a paper supported by several discovery routes; logging each contribution makes that choice inspectable.

**Reader contract.** Supply request, current gap, one paper ID and its versioned abstract. Return records with a facet label, exact excerpt, half-open character offsets [start,end), claim, qualifier and relation in {supports, qualifies, conflicts}. Accept a record only when abstract[start:end] equals its excerpt and the paper ID matches. This checks provenance. Human review still judges whether the excerpt entails the claim. A paper with no usable evidence consumes one read. Keep contradictory records. Restrict the writer to accepted evidence IDs. Mark suggestions combining several sources as hypotheses.

**Proposed pilot protocol.** Build 30 independent question families with two phrasings per family. Allocate 15/5/10 families to development, validation and held-out test before inspecting outputs. The paired test unit is a family, so 20 test prompts yield 10 independent units. Treat this as a pilot for estimating uncertainty. Run both full-session matrices and score prefixes at 5, 10, 15 and 20 reads. For one run per prompt and configuration, the six architecture arms allow up to **2,400 inspections** (20 × 6 × 20), and the 14 individual rankers allow up to **5,600** (20 × 14 × 20). Budget **8,000 test inspections** across both matrices. Reuse the adaptive text + GNN baseline for the primary policy comparison. One PPO test run adds up to 400 inspections (20 prompts × 20 reads), for 8,400 total before early stops. Training rollouts have a separate cost. Prefixes share traces. Two shared states per test prompt (initial and after five reads) yield at most 2,800 abstract–state judgments per reviewer before deduplication: 20 prompts × 2 states × 14 rankers × 5 papers. Cache identical inputs by model/prompt hash while keeping the logical budget per arm identical. In a quality-at-budget experiment freeze the read order up to 20 and score each prefix with the same writer. Evaluate the live early-stop controller separately.

Before running methods, reviewers assign each question 3–5 required facets, mark hard constraints, and define acceptable evidence. Two blinded reviewers independently mark each facet supported and correct (1) or otherwise (0). Preserve raw ratings and adjudicate disagreements. The primary score is supported facets / required facets, macro-averaged by family. Also report supported empirical claims / empirical claims, explicit hard-constraint violations, resource usage and unanswered facets. For an answer with zero empirical claims, citation-support precision is undefined; retain the question in the primary coverage metric. Use 10,000 paired bootstrap draws of families to compare adaptive GNN with adaptive DeepWalk, adaptive text alone, fixed GNN and adaptive citation-only. Report confidence intervals and individual family differences.

## F. LLM-guided baseline versus PPO selector

**Controlled comparison.** Both arms use the same frozen gap planner, abstract reader, writer, rank-fusion candidate generator and initial text anchors. The baseline takes the highest fused score. PPO scores every eligible candidate and chooses one. Cap the shortlist at 50 after rank fusion in both arms. Exclude read papers. Selection sees titles, cached retrieval features, previously read evidence and the open gap. Only the reader sees the newly selected abstract after the action. Run a maximum of 20 reads or stop on pool exhaustion. Use fixed-budget prefixes for the experiment and evaluate user-facing early stopping separately.

**Information-gain reward.** For read t, compute `r_t = judge(query, bank_before_t, verified_excerpts_t)`. Return one score for the read: 0 for off-topic, unsupported or wholly redundant material; 1 for a relevant detail, independent corroboration or qualification; 2 for a distinct relevant mechanism, finding, limitation or well-supported cross-field connection. Log the specific addition, supporting excerpt IDs and any related prior evidence. Score before appending the new records. The same paper can earn a different reward after a different reading history. Cache judgments by query, bank state, excerpts and judge version. Validate judge agreement against human ratings on development traces. The judge supplies training rewards only; the deployed selector runs without it. Reviewers separately score the finished brief for coverage and citation support.

**Policy.** Concatenate each candidate’s normalized SciBERT title vector with question–title cosine, gap–title cosine, four retrieval-route reciprocal ranks (zero if absent), maximum text similarity to a read paper (zero when empty), and remaining-budget fraction. Apply a shared 776→64→1 MLP with tanh. A masked softmax defines the action probabilities. Mean-pool the 64-dimensional candidate activations for a separate scalar value head. Sample during training and take the highest logit during evaluation. Freeze retrieval, LLM and embedding weights.

**PPO pilot.** Collect 32 on-policy episodes per update. Cache old action log probabilities and values. Use discounted returns with γ=1, generalized advantage estimation with λ=0.95, and zero terminal bootstrap on budget or exhaustion. Optimize the clipped surrogate with ratio exp(new_logprob − old_logprob), clip 0.2, value-loss weight 0.5, entropy coefficient 0.01, Adam learning rate 0.0003, four passes and minibatches of 64 transitions. Seeds 0/1/2. Start with a cap of 50 updates per seed (at most 32,000 training reads per seed); select the checkpoint by validation supported-facet coverage. These are the trainer defaults for a full run. The local pilot used two updates of four four-read episodes under seed 0. The smaller smoke checkpoint used one update of two two-read episodes. Record unique training questions, rollout cost and variation across seeds. Repeated episodes on the same few questions do not establish generalization.

**Decision.** Split by question family before generating rollouts. Compare paired held-out coverage at 5, 10, 15 and 20 reads, claim-level citation support, and total inference and training cost. Report family-level differences and uncertainty. Keep the LLM-guided baseline if PPO provides no reproducible improvement.
