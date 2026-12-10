# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.” [W3183048323](https://openalex.org/W3183048323)

“We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.” [W2947216528](https://openalex.org/W2947216528)

## Research directions

Compare Prior Networks (PN) with Non-Bayesian methods, measuring PNs are able to distinguish between data and distributional uncertainty, unlike previous non-Bayesian methods. [W2788907134](https://openalex.org/W2788907134) [W3183048323](https://openalex.org/W3183048323)

Compare Black box variational inference for state space models with Approximate inference procedures for one particular class of models, measuring These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data. [W2271522117](https://openalex.org/W2271522117)

## Open questions

- How does the choice of prior network architecture affect the ability to distinguish between data and distributional uncertainty?
- What are the implications of the correlation between GP uncertainty and prediction error in trained neural networks?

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

**6. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.

**7. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**8. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.

**9. [RLDOCK: A New Method for Predicting RNA–Ligand Interactions](https://openalex.org/W3094603827)**

> The model distinguishes from other approaches in three notable features.

**10. [RLDOCK: A New Method for Predicting RNA–Ligand Interactions](https://openalex.org/W3094603827)**

> First, the model enables exhaustive scanning of all of the possible binding sites, including multiple alternative or coexisting binding sites, for a given ligand-RNA pair.

**11. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.

**12. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> It is a known fact that in measurements, there are inconsistent observations with the largest part of population of observations (outliers).

**13. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> The behaviour of the new approach to joint estimation of states and unknown parameters of nonlinear systems in the case when measurements have non‐Gaussian distributions is illustrated by intensive simulations.

**14. [Deep Neural Networks as Gaussian Processes](https://openalex.org/W2766678531)**

> prior over its parameters is equivalent to a Gaussian process (GP), in the limit of infinite network width.

**15. [Deep Neural Networks as Gaussian Processes](https://openalex.org/W2766678531)**

> We observe that trained neural network accuracy approaches that of the corresponding GP with increasing layer width, and that the GP uncertainty is strongly correlated with trained network prediction error.

**16. [Computational mechanisms of curiosity and goal-directed exploration](https://openalex.org/W2892266804)**

> Conversely, 'model parameter' exploration, compels agents to sample outcomes associated with high uncertainty, if they are informative for their representation of the task structure.
