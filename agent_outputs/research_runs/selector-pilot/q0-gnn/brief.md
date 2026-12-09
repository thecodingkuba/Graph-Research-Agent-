# Which approaches help LLM agents learn what to retain or forget without retraining the base model?

## Findings

To help rectify these issues, we introduce System 2 Attention (S2A), which leverages the ability of LLMs to reason in natural language and follow instructions in order to decide what to attend to. [W4388926587](https://openalex.org/W4388926587)

## Open questions

- The effectiveness of S2A in helping LLM agents learn what to retain or forget without retraining the base model has not been tested.

## Source excerpts

**1. [System 2 Attention (is something you might need too)](https://openalex.org/W4388926587)**

> To help rectify these issues, we introduce System 2 Attention (S2A), which leverages the ability of LLMs to reason in natural language and follow instructions in order to decide what to attend to.

**2. [System 2 Attention (is something you might need too)](https://openalex.org/W4388926587)**

> S2A regenerates the input context to only include the relevant portions, before attending to the regenerated context to elicit the final response.
