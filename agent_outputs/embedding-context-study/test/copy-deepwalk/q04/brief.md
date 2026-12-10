# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.” [W2947216528](https://openalex.org/W2947216528)

“In contrast to classical state-estimation techniques, our method learns the missing terms in the mathematical model and a state estimate simultaneously from an approximate Bayesian perspective.” [W4387540966](https://openalex.org/W4387540966)

## Research directions

Compare Hidden state exploration with Model parameter exploration, measuring Improved latent structure learning from noisy observations and temporal data ordering. [W2892266804](https://openalex.org/W2892266804)

Compare Approximate Bayesian perspective with Classical state-estimation techniques, measuring Learning missing terms in mathematical models and state estimates simultaneously. [W4387540966](https://openalex.org/W4387540966)

## Open questions

- How does hidden state exploration differ from model parameter exploration in terms of uncertainty distinction?
- What are the specific advantages of the approximate Bayesian perspective over classical state-estimation techniques in learning missing terms and state estimates?

## Source excerpts

**1. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**2. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> Diagnostic experiments quantify reasons softmax confidence can fail, finding that extrapolations are less to blame than overlap between training and OOD data in final-layer representations.

**3. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> It describes why low-dimensional intuitions about softmax confidence are misleading.

**4. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data, where it is assumed that meaningful correlation structure exists across time.

**5. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> Consequently, much work in time-series modeling focuses on approximate inference procedures for one particular class of models.

**6. [Computational mechanisms of curiosity and goal-directed exploration](https://openalex.org/W2892266804)**

> 'Hidden state' exploration motivates agents to sample unambiguous observations to accurately infer the (hidden) state of the world.

**7. [Computational mechanisms of curiosity and goal-directed exploration](https://openalex.org/W2892266804)**

> Conversely, 'model parameter' exploration, compels agents to sample outcomes associated with high uncertainty, if they are informative for their representation of the task structure.

**8. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.

**9. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> As a result, different types and sources of uncertainty have been identified and various approaches to measure and quantify uncertainty in neural networks have been proposed.

**10. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**11. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.

**12. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.

**13. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> In contrast to classical state-estimation techniques, our method learns the missing terms in the mathematical model and a state estimate simultaneously from an approximate Bayesian perspective.
