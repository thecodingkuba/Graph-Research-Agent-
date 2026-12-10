# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“In particular, some of these measures seek to distinguish different sources and to separate different types of uncertainty, such as the reducible (epistemic) and the irreducible (aleatoric) part of the total uncertainty in a prediction.” [W3173017111](https://openalex.org/W3173017111)

## Research directions

Compare Prior Networks (PN) with Non-Bayesian methods, measuring ability to distinguish between data and distributional uncertainty. [W2788907134](https://openalex.org/W2788907134) [W3173017111](https://openalex.org/W3173017111)

## Open questions

- How do prior networks specifically distinguish between data and distributional uncertainty?
- What are the limitations of the existing definition for the calibration of regression uncertainty in distinguishing informative from non-informative uncertainty predictions?

## Source excerpts

**1. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**2. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> As a result, different types and sources of uncertainty have been identified and various approaches to measure and quantify uncertainty in neural networks have been proposed.

**3. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**4. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> It is often remarked that neural networks fail to increase their uncertainty when predicting on data far from the training distribution.

**5. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.

**6. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**7. [How to measure uncertainty in uncertainty sampling for active learning](https://openalex.org/W3173017111)**

> In particular, some of these measures seek to distinguish different sources and to separate different types of uncertainty, such as the reducible (epistemic) and the irreducible (aleatoric) part of the total uncertainty in a prediction.

**8. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.

**9. [Assigning confidence to molecular property prediction](https://openalex.org/W3131613240)**

> Next, the authors discuss property simulation via computations of binding affinity in detail.

**10. [Assigning confidence to molecular property prediction](https://openalex.org/W3131613240)**

> Lastly, they investigate how these uncertainties propagate to generative models, as they are usually coupled with property predictors.

**11. [Deep Gaussian Processes for Multi-fidelity Modeling](https://openalex.org/W2902397622)**

> This arises in both fundamental machine learning procedures such as Bayesian optimization, as well as more practical science and engineering applications.

**12. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.

**13. ["Why Should You Trust My Explanation?" Understanding Uncertainty in LIME Explanations](https://openalex.org/W2948698627)**

> Focusing on the method "Local Interpretable Model-agnostic Explanations" (LIME), we demonstrate the presence of two sources of uncertainty, namely the randomness in its sampling procedure and the variation of interpretation quality across different input data points.

**14. [Network Reconstruction From High-Dimensional Ordinary Differential Equations](https://openalex.org/W2509445763)**

> Most existing methods for parameter estimation in ordinary differential equations estimate the derivatives from noisy observations.

**15. [Learning stable and predictive structures in kinetic systems](https://openalex.org/W2990645394)**

> The algorithm assumes the existence of an underlying, invariant kinetic model, a key criterion for reproducible research.

**16. [Learning stable and predictive structures in kinetic systems](https://openalex.org/W2990645394)**

> The identified variables and models allow for a concise description of the dynamics across multiple experimental settings and can be used for prediction in unseen experiments.
