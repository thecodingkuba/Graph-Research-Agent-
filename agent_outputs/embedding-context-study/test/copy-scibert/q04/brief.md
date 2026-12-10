# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data, where it is assumed that meaningful correlation structure exists across time.” [W2271522117](https://openalex.org/W2271522117)

## Research directions

Compare Prior Networks with Previous non-Bayesian methods, measuring Prior Networks are able to distinguish between data and distributional uncertainty, unlike previous non-Bayesian methods which cannot do so. [W2788907134](https://openalex.org/W2788907134) [W2178323921](https://openalex.org/W2178323921)

Compare Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks with Linear estimation algorithms, measuring Tensor methods can learn latent structure both from noisy observations and from the temporal ordering in the data, which linear estimation,. [W2178323921](https://openalex.org/W2178323921) [W2255253655](https://openalex.org/W2255253655)

## Open questions

- How does the temporal ordering in the data influence the ability of tensor methods to learn latent structure?
- What is the impact of capturing key SARs using quantum mechanics on the robustness of predictions for more complex pharmaceuticals?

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

**6. [Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks](https://openalex.org/W2178323921)**

> A common challenge of stochastic models is to calibrate a large number of model parameters against the experimental data.

**7. [Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks](https://openalex.org/W2178323921)**

> whether a change in model parameters can lead to a significant qualitative change in model behaviour (bifurcation).

**8. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> These models have the advantage of learning latent structure both from noisy observations and from the temporal ordering in the data, where it is assumed that meaningful correlation structure exists across time.

**9. [Black box variational inference for state space models](https://openalex.org/W2271522117)**

> Consequently, much work in time-series modeling focuses on approximate inference procedures for one particular class of models.

**10. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> The presence of outliers can significantly reduce the efficiency of linear estimation algorithms derived on the assumptions that observations have Gaussian distributions.

**11. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> Because of increased practical value in robust filtering as well as the rate of convergence, the modified extended Masreliez–Martin filter presents the natural frame for realization of the joint state and parameter estimator of nonlinear stochastic systems.

**12. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**13. [Structural Identifiability of Dynamic Systems Biology Models](https://openalex.org/W2541490590)**

> A powerful way of gaining insight into biological systems is by creating a nonlinear differential equation model, which usually contains many unknown parameters.

**14. [Structural Identifiability of Dynamic Systems Biology Models](https://openalex.org/W2541490590)**

> Structural identifiability is a prerequisite for parameter estimation, and should be assessed before exploiting a model.
