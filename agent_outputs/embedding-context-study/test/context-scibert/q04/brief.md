# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data, where it is assumed that meaningful correlation structure exists across time.” [W2271522117](https://openalex.org/W2271522117)

## Research directions

Compare Prior Networks with Previous non-Bayesian methods, measuring PNs are able to distinguish between data and distributional uncertainty in experiments on synthetic and MNIST and CIFAR-10 data. [W2788907134](https://openalex.org/W2788907134) [W3167724130](https://openalex.org/W3167724130)

Compare Black box variational inference for state space models with Approximate inference procedures, measuring These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data. [W2271522117](https://openalex.org/W2271522117)

## Open questions

- How does the temporal ordering in the data influence the learning of latent structure in state space models?
- What are the implications of learning missing terms in mathematical models for state estimation of physical systems with unknown governing equations?

## Source excerpts

**1. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**2. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> Diagnostic experiments quantify reasons softmax confidence can fail, finding that extrapolations are less to blame than overlap between training and OOD data in final-layer representations.

**3. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> It describes why low-dimensional intuitions about softmax confidence are misleading.

**4. [Quantum-Mechanical Approach to Predicting the Carcinogenic Potency of N -Nitroso Impurities in Pharmaceuticals](https://openalex.org/W4319293710)**

> The model distinguishes compounds in three potency categories with 77% accuracy in external testing, which surpasses the reproducibility of rodent cancer bioassays and constraints imposed by limited (high-quality) data.

**5. [Quantum-Mechanical Approach to Predicting the Carcinogenic Potency of N -Nitroso Impurities in Pharmaceuticals](https://openalex.org/W4319293710)**

> The robustness of predictions for more complex pharmaceuticals is maximized by capturing key SARs using quantum mechanics, that is, by hinging the model on the underlying chemistry versus chemicals in the training set.

**6. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data, where it is assumed that meaningful correlation structure exists across time.

**7. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> Consequently, much work in time-series modeling focuses on approximate inference procedures for one particular class of models.

**8. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> It is a known fact that in measurements, there are inconsistent observations with the largest part of population of observations (outliers).

**9. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> The presence of outliers can significantly reduce the efficiency of linear estimation algorithms derived on the assumptions that observations have Gaussian distributions.

**10. [Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks](https://openalex.org/W2178323921)**

> A common challenge of stochastic models is to calibrate a large number of model parameters against the experimental data.

**11. [Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks](https://openalex.org/W2178323921)**

> whether a change in model parameters can lead to a significant qualitative change in model behaviour (bifurcation).

**12. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.

**13. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> In contrast to classical state-estimation techniques, our method learns the missing terms in the mathematical model and a state estimate simultaneously from an approximate Bayesian perspective.
