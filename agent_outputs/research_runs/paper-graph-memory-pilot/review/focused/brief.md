# Which approaches help LLM agents learn what to retain or forget without retraining the base model?

## Findings

“In this paper, we propose Negative Preference Optimization (NPO), a simple alignment-inspired method that could efficiently and effectively unlearn a target dataset.” [W4394708837](https://openalex.org/W4394708837)

“Through experiments on synthetic data and the benchmark TOFU dataset, we demonstrate that NPO-based methods achieve a better balance between unlearning the undesirable data and maintaining the model's utilities.” [W4394708837](https://openalex.org/W4394708837)

## Research directions

Compare NPO with None of the baselines, measuring Effective unlearning of the target dataset without retraining the base model. [W4390833824](https://openalex.org/W4390833824)

## Open questions

- What are the specific conditions under which NPO achieves better unlearning results?
- How does NPO's effectiveness compare to other methods in handling different types of data?

## Source excerpts

**1. [Negative Preference Optimization: From Catastrophic Collapse to Effective Unlearning](https://openalex.org/W4394708837)**

> In this paper, we propose Negative Preference Optimization (NPO), a simple alignment-inspired method that could efficiently and effectively unlearn a target dataset.

**2. [Negative Preference Optimization: From Catastrophic Collapse to Effective Unlearning](https://openalex.org/W4394708837)**

> Through experiments on synthetic data and the benchmark TOFU dataset, we demonstrate that NPO-based methods achieve a better balance between unlearning the undesirable data and maintaining the model's utilities.

**3. [TOFU: A Task of Fictitious Unlearning for LLMs](https://openalex.org/W4390833824)**

> To address this challenge, we present TOFU, a Task of Fictitious Unlearning, as a benchmark aimed at helping deepen our understanding of unlearning.

**4. [TOFU: A Task of Fictitious Unlearning for LLMs](https://openalex.org/W4390833824)**

> Importantly, none of the baselines we consider show effective unlearning motivating continued efforts to develop approaches for unlearning that effectively tune models so that they truly behave as if they were never trained on the forget data at all.

**5. [Think-in-Memory: Recalling and Post-thinking Enable LLMs with Long-Term Memory](https://openalex.org/W4388748032)**

> On the contrary, humans can keep thoughts in the memory and recall them without repeated reasoning.

**6. [Think-in-Memory: Recalling and Post-thinking Enable LLMs with Long-Term Memory](https://openalex.org/W4388748032)**

> Thus, TiM can eliminate the issue of repeated reasoning by saving the post-thinking thoughts as the history.
