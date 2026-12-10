# How can time series forecasters construct reliable prediction intervals for changing observations?

## Findings

The psupertime approach, introduced in W4226478228, uses time-series labels as input and identifies genes that vary coherently along a time series, in addition to pseudotime values for individual cells, and a classifier that can be used to estimate labels for new data with unknown or differing labels. [W4226478228](https://openalex.org/W4226478228)

## Research directions

{"research_question": "How can time series forecasters construct reliable prediction intervals for changing observations by incorporating additional features or models that account for the changing nature of the observations?"}? [W4226478228](https://openalex.org/W4226478228)

## Open questions

- The evidence provided focuses on the psupertime approach and its application in pseudotime analysis for time-series single-cell RNA-seq data. It does not specifically address the construction of prediction intervals for changing observations, which is the query.
- The Sig-Wasserstein GANs for conditional time series generation (W4388464971) and Self-Supervised Transformer for Sparse and Irregularly Sampled Multivariate Clinical Time-Series (W4283370926) evidence do not directly relate to the construction of prediction intervals for changing observations.

## Source excerpts

**1. [psupertime: supervised pseudotime analysis for time-series single-cell RNA-seq data](https://openalex.org/W4226478228)**

> RESULTS: We introduce psupertime, a supervised pseudotime approach based on a regression model, which explicitly uses time-series labels as input.

**2. [psupertime: supervised pseudotime analysis for time-series single-cell RNA-seq data](https://openalex.org/W4226478228)**

> It identifies genes that vary coherently along a time series, in addition to pseudotime values for individual cells, and a classifier that can be used to estimate labels for new data with unknown or differing labels.

**3. [Sig‐Wasserstein GANs for conditional time series generation](https://openalex.org/W4388464971)**

> To overcome these challenges, motivated by the autoregressive models in econometric, we are interested in the conditional distribution of future time series given the past information.

**4. [Sig‐Wasserstein GANs for conditional time series generation](https://openalex.org/W4388464971)**

> In particular, we develop the conditional Sig‐ metric that captures the conditional joint law of time series models and use it as a discriminator.

**5. [Self-Supervised Transformer for Sparse and Irregularly Sampled Multivariate Clinical Time-Series](https://openalex.org/W4283370926)**

> Multivariate time-series data are frequently observed in critical care settings and are typically characterized by sparsity (missing information) and irregular time intervals.
