# What was already in the papers the agent read?

On four fixed questions, the ranked GraphSAGE agent with title reranking opened 20 papers per question and withheld every final answer. We applied a second pass to those same abstracts. It returned the three highest-ranked passages from different papers with exact source offsets. On **three of four questions**, the first passage directly answered the question. The broad persistent-memory query produced a useful starting point but no validated retention rule. Codex reviewed all 12 passages against their original abstracts. The three narrow questions were hand-picked. This small, unblinded follow-up measures the usefulness of a reading list. [Plan](plan.json) · [All 12 judgments](source-review.json)

| Question | What the first passage established |
|---|---|
| Which parameters does LoRA train? | The model freezes its original weights and trains two low-rank factors whose product represents the change in weights. [Passages](queries/low-rank-adaptation/passages-for-review.json) |
| How does sparse expert routing work? | One implementation sends each token to the top-ranked expert under a routing function. [Passages](queries/sparse-experts/passages-for-review.json) |
| How do diffusion models generate images from noise? | An example describes successive synthesis steps starting at random noise, with text conditioning changing through sampling. [Passages](queries/image-generation/passages-for-review.json) |
| How could an LLM agent learn what to retain or forget? | Think-in-Memory retrieves stored thoughts before responding and updates them after responding. The source leaves open how to learn those decisions from their downstream usefulness. [Passages](queries/agent-memory/passages-for-review.json) |

## Reviewed example for the persistent-memory query

The agent reached *Think-in-Memory* on read 3, *RET-LLM* on read 6, and *ChatDB* on read 17. These supply three concrete design choices. TiM separates recall from post-response memory updates and describes insert, forget, and merge operations. RET-LLM represents facts as triples in a read/write store. ChatDB gives an LLM access to an external SQL memory and evaluates its reasoning on a synthetic task. The route also spent reads on serving and KV-cache compression, which address a different memory problem. [Reading trajectory](queries/agent-memory/trace.json) · [Think-in-Memory](https://openalex.org/W4388748032) · [RET-LLM](https://openalex.org/W4378509422) · [ChatDB](https://openalex.org/W4379933140)

**Research hypothesis.** Keep the base LLM fixed and train a separate policy to choose which external records to keep, merge, or drop. Compare it with recency-based eviction under the same memory budget. Measure later task success and the rate at which an agent needs an item it previously dropped. This is a proposed experiment. The inspected passages establish building blocks and leave the novelty and downstream benefit open.

The CLI exposes the passages for review and marks the generated brief as an automated draft. A separate two-read distillation run exercised that path end to end. [CLI output](cli-validation/brief.md)
