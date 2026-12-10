# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“In particular, some of these measures seek to distinguish different sources and to separate different types of uncertainty, such as the reducible (epistemic) and the irreducible (aleatoric) part of the total uncertainty in a prediction.” [W3173017111](https://openalex.org/W3173017111)

“It is often remarked that neural networks fail to increase their uncertainty when predicting on data far from the training distribution.” [W3167724130](https://openalex.org/W3167724130)

“Diagnostic experiments quantify reasons softmax confidence can fail, finding that extrapolations are less to blame than overlap between training and OOD data in final-layer representations.” [W3167724130](https://openalex.org/W3167724130)

## Research directions

Compare Prior Networks (PN) with Non-Bayesian methods, measuring ability to distinguish between data and distributional uncertainty. [W2788907134](https://openalex.org/W2788907134) [W3167724130](https://openalex.org/W3167724130)

Compare CausalKinetiX framework with Discrete time, noisy observations, measuring identification of structure from heterogeneous experiments. [W2990645394](https://openalex.org/W2990645394)

## Open questions

- How does the CausalKinetiX framework handle uncertainty in kinetic systems?
- What are the limitations of the existing definition for the calibration of regression uncertainty?

## Source excerpts

**1. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**2. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**3. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.

**4. [How to measure uncertainty in uncertainty sampling for active learning](https://openalex.org/W3173017111)**

> In particular, some of these measures seek to distinguish different sources and to separate different types of uncertainty, such as the reducible (epistemic) and the irreducible (aleatoric) part of the total uncertainty in a prediction.

**5. [Network Reconstruction From High-Dimensional Ordinary Differential Equations](https://openalex.org/W2509445763)**

> We propose a novel approach that does not involve derivative estimation.

**6. [Learning stable and predictive structures in kinetic systems](https://openalex.org/W2990645394)**

> We introduce a computationally efficient framework, called CausalKinetiX, that identifies structure from discrete time, noisy observations, generated from heterogeneous experiments.

**7. [Learning stable and predictive structures in kinetic systems](https://openalex.org/W2990645394)**

> The identified variables and models allow for a concise description of the dynamics across multiple experimental settings and can be used for prediction in unseen experiments.

**8. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> It is often remarked that neural networks fail to increase their uncertainty when predicting on data far from the training distribution.

**9. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> Diagnostic experiments quantify reasons softmax confidence can fail, finding that extrapolations are less to blame than overlap between training and OOD data in final-layer representations.

**10. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.

**11. [The Sense of Confidence during Probabilistic Learning: A Normative Account](https://openalex.org/W580437509)**

> Learning in a stochastic environment consists of estimating a model from a limited amount of noisy data, and is therefore inherently uncertain.

**12. [The Sense of Confidence during Probabilistic Learning: A Normative Account](https://openalex.org/W580437509)**

> Learning and estimating confidence in what has been learned appear to be two intimately related abilities, suggesting that they arise from a single inference process.

**13. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.

**14. [Assigning confidence to molecular property prediction](https://openalex.org/W3131613240)**

> Accordingly, considering sources of uncertainty leads to better-informed validations, more reliable predictions and more realistic expectations of the entire workflow.
