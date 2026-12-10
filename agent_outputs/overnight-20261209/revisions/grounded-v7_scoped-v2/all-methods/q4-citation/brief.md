# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“A common challenge of stochastic models is to calibrate a large number of model parameters against the experimental data.” [W2178323921](https://openalex.org/W2178323921)

## Research directions

Compare Prior Networks with Non-Bayesian methods, measuring Prior Networks are able to distinguish between data and distributional uncertainty in synthetic and MNIST and CIFAR-10 data experiments. [W2788907134](https://openalex.org/W2788907134)

Compare Tensor methods with Linear estimation algorithms, measuring Tensor methods can calibrate a large number of model parameters against experimental data. [W2178323921](https://openalex.org/W2178323921) [W2255253655](https://openalex.org/W2255253655)

## Open questions

- How does the presence of outliers affect the efficiency of linear estimation algorithms?
- What is the practical value of robust filtering in the context of joint state and parameter estimation of stochastic nonlinear systems?

## Source excerpts

**1. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**2. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.

**3. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data, where it is assumed that meaningful correlation structure exists across time.

**4. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> Consequently, much work in time-series modeling focuses on approximate inference procedures for one particular class of models.

**5. [Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks](https://openalex.org/W2178323921)**

> A common challenge of stochastic models is to calibrate a large number of model parameters against the experimental data.

**6. [Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks](https://openalex.org/W2178323921)**

> whether a change in model parameters can lead to a significant qualitative change in model behaviour (bifurcation).

**7. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> The presence of outliers can significantly reduce the efficiency of linear estimation algorithms derived on the assumptions that observations have Gaussian distributions.

**8. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> Because of increased practical value in robust filtering as well as the rate of convergence, the modified extended Masreliez–Martin filter presents the natural frame for realization of the joint state and parameter estimator of nonlinear stochastic systems.
