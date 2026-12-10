# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data, where it is assumed that meaningful correlation structure exists across time.” [W2271522117](https://openalex.org/W2271522117)

## Research directions

Compare Prior Networks with Previous non-Bayesian methods, measuring ability to distinguish between data and distributional uncertainty. [W2788907134](https://openalex.org/W2788907134) [W2271522117](https://openalex.org/W2271522117)

## Open questions

- How does the presence of outliers affect the efficiency of linear estimation algorithms in noisy observation scenarios?
- What is the impact of increased practical value in robust filtering on the rate of convergence of the modified extended Masreliez–Martin filter?

## Source excerpts

**1. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**2. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> Diagnostic experiments quantify reasons softmax confidence can fail, finding that extrapolations are less to blame than overlap between training and OOD data in final-layer representations.

**3. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> It describes why low-dimensional intuitions about softmax confidence are misleading.

**4. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> The presence of outliers can significantly reduce the efficiency of linear estimation algorithms derived on the assumptions that observations have Gaussian distributions.

**5. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> Because of increased practical value in robust filtering as well as the rate of convergence, the modified extended Masreliez–Martin filter presents the natural frame for realization of the joint state and parameter estimator of nonlinear stochastic systems.

**6. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data, where it is assumed that meaningful correlation structure exists across time.

**7. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> Consequently, much work in time-series modeling focuses on approximate inference procedures for one particular class of models.

**8. [Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks](https://openalex.org/W2178323921)**

> A common challenge of stochastic models is to calibrate a large number of model parameters against the experimental data.

**9. [Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks](https://openalex.org/W2178323921)**

> whether a change in model parameters can lead to a significant qualitative change in model behaviour (bifurcation).

**10. [Network Reconstruction From High-Dimensional Ordinary Differential Equations](https://openalex.org/W2509445763)**

> We propose a novel approach that does not involve derivative estimation.
