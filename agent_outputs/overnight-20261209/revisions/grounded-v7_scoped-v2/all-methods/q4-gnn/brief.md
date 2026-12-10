# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.” [W3183048323](https://openalex.org/W3183048323)

## Research directions

Compare Prior Networks (PN) with Non-Bayesian methods, measuring ability to distinguish between data and distributional uncertainty. [W2788907134](https://openalex.org/W2788907134) [W3183048323](https://openalex.org/W3183048323)

Compare Deep Gaussian Processes (DGP) with Existing methods exploiting compositional structure, measuring reduction in overfitting. [W2902397622](https://openalex.org/W2902397622)

## Open questions

- How does the choice of prior in Prior Networks affect the ability to distinguish between data and distributional uncertainty?
- What are the limitations of the existing definition for the calibration of regression uncertainty, and how can it be improved?

## Source excerpts

**1. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**2. [Learning stable and predictive structures in kinetic systems](https://openalex.org/W2990645394)**

> The algorithm assumes the existence of an underlying, invariant kinetic model, a key criterion for reproducible research.

**3. [Learning stable and predictive structures in kinetic systems](https://openalex.org/W2990645394)**

> The identified variables and models allow for a concise description of the dynamics across multiple experimental settings and can be used for prediction in unseen experiments.

**4. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**5. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> It is often remarked that neural networks fail to increase their uncertainty when predicting on data far from the training distribution.

**6. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> Yet naively using softmax confidence as a proxy for uncertainty achieves modest success in tasks exclusively testing for this, e.g., out-of-distribution (OOD) detection.

**7. [Deep Gaussian Processes for Multi-fidelity Modeling](https://openalex.org/W2902397622)**

> This arises in both fundamental machine learning procedures such as Bayesian optimization, as well as more practical science and engineering applications.

**8. [Deep Gaussian Processes for Multi-fidelity Modeling](https://openalex.org/W2902397622)**

> This allows for capturing nonlinear correlations between fidelities with lower risk of overfitting than existing methods exploiting compositional structure, which are conversely burdened by structural assumptions and constraints.

**9. [How to measure uncertainty in uncertainty sampling for active learning](https://openalex.org/W3173017111)**

> In particular, some of these measures seek to distinguish different sources and to separate different types of uncertainty, such as the reducible (epistemic) and the irreducible (aleatoric) part of the total uncertainty in a prediction.

**10. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> As a result, different types and sources of uncertainty have been identified and various approaches to measure and quantify uncertainty in neural networks have been proposed.

**11. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**12. [Network Reconstruction From High-Dimensional Ordinary Differential Equations](https://openalex.org/W2509445763)**

> We propose a novel approach that does not involve derivative estimation.

**13. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.

**14. [Computational mechanisms of curiosity and goal-directed exploration](https://openalex.org/W2892266804)**

> 'Hidden state' exploration motivates agents to sample unambiguous observations to accurately infer the (hidden) state of the world.

**15. [Computational mechanisms of curiosity and goal-directed exploration](https://openalex.org/W2892266804)**

> Conversely, 'model parameter' exploration, compels agents to sample outcomes associated with high uncertainty, if they are informative for their representation of the task structure.

**16. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data, where it is assumed that meaningful correlation structure exists across time.

**17. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> Consequently, much work in time-series modeling focuses on approximate inference procedures for one particular class of models.

**18. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.
