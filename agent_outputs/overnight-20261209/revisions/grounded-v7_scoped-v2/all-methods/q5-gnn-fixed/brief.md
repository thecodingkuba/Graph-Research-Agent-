# Which assumptions and experiments separate aleatoric and epistemic uncertainty in predictions?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.” [W4310222865](https://openalex.org/W4310222865)

“Moreover, uncertainty estimation in predictions (epistemic uncertainty) enabled identifying predictions associated with lower and higher error.” [W4310222865](https://openalex.org/W4310222865)

“This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.” [W4319074048](https://openalex.org/W4319074048)

“Because total variance is comparable with its aleatoric contribution reflecting irreducible error inherent to the dataset (as opposed to the epistemic contribution due to the model itself), this level of accuracy is probably the upper limit achievable with the currently known collection of drugs.” [W3048788615](https://openalex.org/W3048788615)

## Research directions

Compare Prior Networks (PNs) with Non-Bayesian methods, measuring ability to distinguish between data and distributional uncertainty in synthetic and MNIST and CIFAR-10 data experiments. [W2788907134](https://openalex.org/W2788907134) [W2911789160](https://openalex.org/W2911789160)

Compare Bayesian approach with Non-Bayesian approaches, measuring statistically principled way through sampling from the posterior distribution. [W4310222865](https://openalex.org/W4310222865) [W4319074048](https://openalex.org/W4319074048)

## Open questions

- What are the specific sources of aleatoric and epistemic uncertainties in the experiments conducted on synthetic and MNIST and CIFAR-10 data?
- How does the Bayesian approach estimate uncertainty in a statistically principled way compared to non-Bayesian methods?

## Source excerpts

**1. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**2. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> This work proposes a new framework for modeling predictive uncertainty called Prior Networks (PNs) which explicitly models distributional uncertainty.

**3. [Generating with Confidence: Uncertainty Quantification for Black-box Large Language Models](https://openalex.org/W4378945636)**

> In this work, we investigate UQ in NLG for *black-box* LLMs.

**4. [Generating with Confidence: Uncertainty Quantification for Black-box Large Language Models](https://openalex.org/W4378945636)**

> We first differentiate *uncertainty* vs *confidence*: the former refers to the ``dispersion'' of the potential predictions for a fixed input, and the latter refers to the confidence on a particular prediction/generation.

**5. [Bayesian semi-supervised learning for uncertainty-calibrated prediction of molecular properties and active learning](https://openalex.org/W2911789160)**

> Semi-supervised learning disentangles representation learning and regression, keeping uncertainty estimates accurate in the low data limit and allowing the model to start active learning from a small initial pool of training data.

**6. [Bayesian semi-supervised learning for uncertainty-calibrated prediction of molecular properties and active learning](https://openalex.org/W2911789160)**

> The Bayesian approach estimates uncertainty in a statistically principled way through sampling from the posterior distribution.

**7. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.

**8. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Moreover, uncertainty estimation in predictions (epistemic uncertainty) enabled identifying predictions associated with lower and higher error.

**9. [How to measure uncertainty in uncertainty sampling for active learning](https://openalex.org/W3173017111)**

> The predictions as well as the measures used to quantify the degree of uncertainty, such as entropy, are traditionally of a probabilistic nature.

**10. [How to measure uncertainty in uncertainty sampling for active learning](https://openalex.org/W3173017111)**

> In particular, some of these measures seek to distinguish different sources and to separate different types of uncertainty, such as the reducible (epistemic) and the irreducible (aleatoric) part of the total uncertainty in a prediction.

**11. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**12. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> The modeling of these uncertainties based on deterministic neural networks, Bayesian neural networks (BNNs), ensemble of neural networks, and test-time data augmentation approaches is introduced and different branches of these fields as well as the latest developments are discussed.

**13. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.

**14. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> Our experiments suggest that atomic uncertainty can detect unseen chemical structures and identify chemical species whose data are potentially associated with significant noise.

**15. [Conformal Prediction with Large Language Models for Multi-Choice Question Answering](https://openalex.org/W4378942327)**

> We also investigate the exchangeability assumption required by conformal prediction to out-of-subject questions, which may be a more realistic scenario for many practical applications.

**16. [Minimal-uncertainty prediction of general drug-likeness based on Bayesian neural networks](https://openalex.org/W3048788615)**

> Because total variance is comparable with its aleatoric contribution reflecting irreducible error inherent to the dataset (as opposed to the epistemic contribution due to the model itself), this level of accuracy is probably the upper limit achievable with the currently known collection of drugs.

**17. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> We introduce a set of quantitative criteria to capture different uncertainty aspects and then use these criteria to compare MC-dropout, Deep Ensembles, and bootstrapping, both theoretically in a unified framework that separates aleatoric/epistemic uncertainty and experimentally on public data sets.

**18. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> In this paper, we quantitatively compare scalable techniques for uncertainty estimation in GCNNs.
