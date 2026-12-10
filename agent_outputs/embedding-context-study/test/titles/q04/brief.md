# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data, where it is assumed that meaningful correlation structure exists across time.” [W2271522117](https://openalex.org/W2271522117)

## Research directions

Compare Prior Networks (PNs) with traditional state-estimation techniques, measuring ability to distinguish between data and distributional uncertainty. [W2788907134](https://openalex.org/W2788907134)

Compare Black box variational inference for state space models with traditional state-estimation techniques, measuring ability to learn latent structure from noisy observations and temporal ordering. [W2271522117](https://openalex.org/W2271522117)

## Open questions

- How does the learning of missing terms in the mathematical model affect the state estimate?
- What is the impact of the temporal ordering assumption on the state estimation accuracy?

## Source excerpts

**1. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**2. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.

**3. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> In contrast to classical state-estimation techniques, our method learns the missing terms in the mathematical model and a state estimate simultaneously from an approximate Bayesian perspective.

**4. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data, where it is assumed that meaningful correlation structure exists across time.

**5. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> Consequently, much work in time-series modeling focuses on approximate inference procedures for one particular class of models.
