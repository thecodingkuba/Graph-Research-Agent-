# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“To jointly address these issues, we propose a method of learning confidence estimates for neural networks that is simple to implement and produces intuitively interpretable outputs.” [W2786712888](https://openalex.org/W2786712888)

“Bayesian inference is especially compelling for deep neural networks.” [W3003921671](https://openalex.org/W3003921671)

“(3) The structure of neural networks gives rise to a structured prior in function space, which reflects the inductive biases of neural networks that help them generalize.” [W3003921671](https://openalex.org/W3003921671)

## Research directions

Compare Introduce a structured prior in function space with Use a standard neural network without prior, measuring Improved ability to distinguish uncertainty due to noisy observations from uncertainty about parameters. [W2786712888](https://openalex.org/W2786712888) [W3003921671](https://openalex.org/W3003921671)

Compare Apply Bayesian inference with Apply frequentist inference, measuring More accurate estimation of uncertainty in model predictions. [W3003921671](https://openalex.org/W3003921671)

## Open questions

- What is the impact of the structured prior on the model's performance in noisy environments?
- How does the use of Bayesian inference affect the model's ability to handle parameter uncertainty?

## Source excerpts

**1. [Learning Confidence for Out-of-Distribution Detection in Neural Networks](https://openalex.org/W2786712888)**

> To jointly address these issues, we propose a method of learning confidence estimates for neural networks that is simple to implement and produces intuitively interpretable outputs.

**2. [Learning Confidence for Out-of-Distribution Detection in Neural Networks](https://openalex.org/W2786712888)**

> Closely related to this is the task of out-of-distribution detection, where a network must determine whether or not an input is outside of the set on which it is expected to safely perform.

**3. [Confident Learning: Estimating Uncertainty in Dataset Labels](https://openalex.org/W2988175183)**

> Confident learning (CL) is an alternative approach which focuses instead on label quality by characterizing and identifying label errors in datasets, based on the principles of pruning noisy data, counting with probabilistic thresholds to estimate noise, and ranking examples to train with confidence.

**4. [Confident Learning: Estimating Uncertainty in Dataset Labels](https://openalex.org/W2988175183)**

> Whereas numerous studies have developed these principles independently, here, we combine them, building on the assumption of a class-conditional noise process to directly estimate the joint distribution between noisy (given) labels and uncorrupted (unknown) labels.

**5. [The Case for Bayesian Deep Learning](https://openalex.org/W3003921671)**

> Bayesian inference is especially compelling for deep neural networks.

**6. [The Case for Bayesian Deep Learning](https://openalex.org/W3003921671)**

> (3) The structure of neural networks gives rise to a structured prior in function space, which reflects the inductive biases of neural networks that help them generalize.
