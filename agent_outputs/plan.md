# Graph-guided research agent

**Research question.** With the same literature and reading budget, does a selector trained with proximal policy optimization (PPO) produce a better-supported brief than an LLM-guided search that always reads the top-ranked paper?

The user supplies one research query. For example, “Which approaches help LLM agents learn what to retain or forget without retraining the base model?” The output is a cited brief that distinguishes published findings, proposed connections and unresolved questions. The repository supplies citation-trained paper encoders. The [research runner](../scripts/run_research.py), [PPO trainer](../scripts/train_research_policy.py) and [paired evaluation runner](../scripts/evaluate_research.py) are implemented. A local smoke comparison exercised both selectors; held-out quality scores require reviewer grades. [Existing models](../src/models/gnn.py)

## Reading loop

![Reading loop from query to brief, with information-gain judging during PPO training.](figures/research-agent-architecture.png)

SciBERT retrieves five starting papers. At each step, a frozen LLM identifies an evidence gap. The agent retrieves candidates using the original query, the gap, direct citations and neighbors in the GNN embedding space. It merges these lists into a shortlist of up to 50 unread papers. Both selectors use this procedure; their shortlists can diverge after different reads.

The reader inspects one abstract and stores its paper ID, exact excerpt, claim and qualifications. A paper that contributes evidence becomes an anchor for later retrieval. The writer cites this evidence and identifies any gaps remaining when the session ends.

## Training and evaluation

![Matched baseline and PPO sessions, blinded brief evaluation, and secondary retrieval comparisons.](figures/research-agent-methods.png)

**Training signal.** A frozen judge receives the original query, the knowledge bank *before* the read and the new verified excerpts. It awards **0** for repetition, unsupported or off-topic material; **1** for a relevant detail, qualification or independent corroboration; **2** for a distinct finding, mechanism, limitation or supported connection. Reviewers compare papers tied at 2 on the same prior evidence to check whether finer distinctions are reliable.

**Primary outcome.** At 5, 10, 15 and 20 reads, two blinded reviewers measure **evidence coverage**: the fraction of prespecified aspects of a held-out question answered correctly with supporting citations. Compare PPO and baseline briefs on the same questions, weight each question family equally, and report paired uncertainty, citation accuracy and cost.

**Secondary comparisons.** Test all 14 retrieval configurations on identical reading states, then in independent sessions. For the shared-state test, grade the top five candidates for direct evidence addressing the current gap.

- **Seven baselines:** random, in-degree, SciBERT cosine, global and personalized PageRank, common neighbors and Adamic–Adar.
- **Six neural configurations:** for MLP, GraphSAGE and GAT, compare citation-decoder scores with embedding cosine on the same checkpoint.
- **One DeepWalk comparator:** retrieve graph neighbors using random-walk embeddings.

Match the corpus across methods. The archived GAT runs use 8k papers; a 50k comparison requires a matched GAT fit. Six controller variants compare fixed and adaptive reading with text or text + GNN, plus adaptive text with DeepWalk or direct citation neighbors.

**Evaluation status.** The local PPO pilot collected 32 decisions. The judge scored 30 reads at 0 and two at 1. Validation coverage tied across both updates, selecting the first checkpoint after 16 decisions. On the five-read memory question, the ranked baseline retained two excerpts and PPO retained none. The [blinded briefs](research_runs/selector-pilot/review.json) and [50 pooled next-read candidates](research_runs/selector-pilot/next-read-review.json) await human grading. The query-only runner also completed the [full example prompt](research_runs/persistent-memory/brief.md).

The overnight implementation adds query-grounded lexical retrieval, title screening and checks on each validation trajectory. The audit retains failed attempts and records which controller produced each recovery. [Development results](overnight-20261209/trajectory-review/REPORT.md) · [Overnight status](overnight-20261209/STATUS.md)

[Technical specification and checkpoint records](technical-reference.md) · [Encoder schematic](figures/citation-encoders.png) · [Baseline scorers](figures/citation-baselines.png) · [Architecture PDF](figures/research-agent-architecture.pdf) · [Evaluation PDF](figures/research-agent-methods.pdf)
