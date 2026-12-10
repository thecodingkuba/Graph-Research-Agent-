# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“The presence of outliers can significantly reduce the efficiency of linear estimation algorithms derived on the assumptions that observations have Gaussian distributions.” [W2255253655](https://openalex.org/W2255253655)

## Research directions

Compare Prior Networks (PN) with Non-Bayesian methods, measuring ability to distinguish between data and distributional uncertainty. [W2788907134](https://openalex.org/W2788907134)

Compare Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks with Traditional state-estimation techniques, measuring calibration of large number of model parameters against experimental data. [W2178323921](https://openalex.org/W2178323921)

## Open questions

- How does the ensemble approach in ECLAIR (Ensemble Cell Lineage Analysis with Improved Robustness) improve the robustness of lineage predictions?
- What is the impact of outliers on the efficiency of linear estimation algorithms in stochastic nonlinear systems?

## Source excerpts

**1. [Deep Gaussian Processes for Multi-fidelity Modeling](https://openalex.org/W2902397622)**

> Multi-fidelity methods are prominently used when cheaply-obtained, but possibly biased and noisy, observations must be effectively combined with limited or expensive true data in order to construct reliable models.

**2. [Deep Gaussian Processes for Multi-fidelity Modeling](https://openalex.org/W2902397622)**

> In this paper we develop a novel multi-fidelity model which treats layers of a deep Gaussian process as fidelity levels, and uses a variational inference scheme to propagate uncertainty across them.

**3. [Learning stable and predictive structures in kinetic systems](https://openalex.org/W2990645394)**

> We introduce a computationally efficient framework, called CausalKinetiX, that identifies structure from discrete time, noisy observations, generated from heterogeneous experiments.

**4. [Learning stable and predictive structures in kinetic systems](https://openalex.org/W2990645394)**

> The algorithm assumes the existence of an underlying, invariant kinetic model, a key criterion for reproducible research.

**5. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**6. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.

**7. [Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks](https://openalex.org/W2178323921)**

> A common challenge of stochastic models is to calibrate a large number of model parameters against the experimental data.

**8. [Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks](https://openalex.org/W2178323921)**

> whether a change in model parameters can lead to a significant qualitative change in model behaviour (bifurcation).

**9. [Robust lineage reconstruction from high-dimensional single-cell data](https://openalex.org/W2963899128)**

> ECLAIR uses an ensemble approach to improve the robustness of lineage predictions, and provides a quantitative estimate of the uncertainty of lineage branchings.

**10. [Robust lineage reconstruction from high-dimensional single-cell data](https://openalex.org/W2963899128)**

> We present ECLAIR (Ensemble Cell Lineage Analysis with Improved Robustness), a novel computational method for the statistical inference of cell lineage relationships from single-cell gene expression data.

**11. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> The presence of outliers can significantly reduce the efficiency of linear estimation algorithms derived on the assumptions that observations have Gaussian distributions.

**12. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> Because of increased practical value in robust filtering as well as the rate of convergence, the modified extended Masreliez–Martin filter presents the natural frame for realization of the joint state and parameter estimator of nonlinear stochastic systems.
