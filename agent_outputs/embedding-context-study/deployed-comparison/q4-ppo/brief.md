# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.” [W4387540966](https://openalex.org/W4387540966)

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

## Research directions

Compare Prior Networks with Non-Bayesian methods, measuring ability to distinguish between data and distributional uncertainty. [W2788907134](https://openalex.org/W2788907134)

## Open questions

- How can we further improve the ability of Prior Networks to distinguish between data and distributional uncertainty?
- What are the limitations of the existing definition for the calibration of regression uncertainty, and how can they be addressed?

## Source excerpts

**1. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.

**2. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**3. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> Our experiments suggest that atomic uncertainty can detect unseen chemical structures and identify chemical species whose data are potentially associated with significant noise.

**4. [Tensor methods for parameter estimation and bifurcation analysis of stochastic reaction networks](https://openalex.org/W2178323921)**

> A common challenge of stochastic models is to calibrate a large number of model parameters against the experimental data.

**5. [Identifiability analysis for stochastic differential equation models in systems biology](https://openalex.org/W3112752205)**

> Our analysis shows that SDE models can often extract more information about parameters than deterministic descriptions.

**6. [Bayesian parameter estimation for dynamical models in systems biology](https://openalex.org/W4307002224)**

> Systematic analysis of these dynamical systems showed that parameter estimation depends on data sparsity, noise level, and model structure, including the existence of multiple steady states.

**7. [Structural Identifiability of Dynamic Systems Biology Models](https://openalex.org/W2541490590)**

> We present results about models whose identifiability had not been previously determined, report unidentifiabilities that had not been found before, and show how to modify those unidentifiable models to make them identifiable.

**8. [Assessment of Prediction Uncertainty Quantification Methods in Systems Biology](https://openalex.org/W4304758198)**

> Unfortunately, estimating prediction uncertainties accurately is nontrivial, due to the nonlinear dependence of model characteristics on parameters.

**9. [Assessment of Prediction Uncertainty Quantification Methods in Systems Biology](https://openalex.org/W4304758198)**

> In practical applications it is important to quantify these parameter uncertainties as well as the resulting prediction uncertainty, which are uncertainties of potentially time-dependent model characteristics.

**10. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> As a result, different types and sources of uncertainty have been identified and various approaches to measure and quantify uncertainty in neural networks have been proposed.

**11. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**12. [Learning stable and predictive structures in kinetic systems](https://openalex.org/W2990645394)**

> The algorithm assumes the existence of an underlying, invariant kinetic model, a key criterion for reproducible research.

**13. [Learning stable and predictive structures in kinetic systems](https://openalex.org/W2990645394)**

> The identified variables and models allow for a concise description of the dynamics across multiple experimental settings and can be used for prediction in unseen experiments.

**14. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> It is a known fact that in measurements, there are inconsistent observations with the largest part of population of observations (outliers).

**15. [Joint state and parameter robust estimation of stochastic nonlinear systems](https://openalex.org/W2255253655)**

> The presence of outliers can significantly reduce the efficiency of linear estimation algorithms derived on the assumptions that observations have Gaussian distributions.

**16. [Robust lineage reconstruction from high-dimensional single-cell data](https://openalex.org/W2963899128)**

> ECLAIR uses an ensemble approach to improve the robustness of lineage predictions, and provides a quantitative estimate of the uncertainty of lineage branchings.

**17. [Robust lineage reconstruction from high-dimensional single-cell data](https://openalex.org/W2963899128)**

> We present ECLAIR (Ensemble Cell Lineage Analysis with Improved Robustness), a novel computational method for the statistical inference of cell lineage relationships from single-cell gene expression data.

**18. [Systems biology informed deep learning for inferring parameters and hidden dynamics](https://openalex.org/W3099892132)**

> Enforcing these equations effectively adds constraints to the optimization procedure that manifests itself as an imposed structure on the observational data.

**19. [Systems biology informed deep learning for inferring parameters and hidden dynamics](https://openalex.org/W3099892132)**

> Using few scattered and noisy measurements, we are able to infer the dynamics of unobserved species, external forcing, and the unknown model parameters.

**20. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.

**21. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**22. [Network Reconstruction From High-Dimensional Ordinary Differential Equations](https://openalex.org/W2509445763)**

> We propose a novel approach that does not involve derivative estimation.
