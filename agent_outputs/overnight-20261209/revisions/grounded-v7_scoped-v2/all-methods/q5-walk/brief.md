# Which assumptions and experiments separate aleatoric and epistemic uncertainty in predictions?

## Findings

“In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.” [W3014596384](https://openalex.org/W3014596384)

“This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.” [W4319074048](https://openalex.org/W4319074048)

“Moreover, uncertainty estimation in predictions (epistemic uncertainty) enabled identifying predictions associated with lower and higher error.” [W4310222865](https://openalex.org/W4310222865)

“Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.” [W4310222865](https://openalex.org/W4310222865)

“For uncertainty quantification, we efficiently model both aleatoric and epistemic uncertainty by learning discrete traction distributions and probability densities of the traction predictor's latent features.” [W4400877442](https://openalex.org/W4400877442)

## Research directions

Compare Test-time augmentation with No augmentation, measuring Improved segmentation accuracy in medical image segmentation with convolutional neural networks. [W3167724130](https://openalex.org/W3167724130) [W2887976372](https://openalex.org/W2887976372)

Compare Deep Evidential Traversability Learning with No learning of traction distributions and probability densities, measuring Handling aleatoric uncertainty and penalizing trajectories moving through terrain with high epistemic uncertainty. [W4400877442](https://openalex.org/W4400877442)

## Open questions

- What are the specific biases that encourage softmax confidence to correlate with epistemic uncertainty?
- How does the role of aleatoric/epistemic uncertainty vary in relation to the target data set features in deep learning-based molecular property prediction?

## Source excerpts

**1. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.

**2. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**3. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.

**4. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Moreover, uncertainty estimation in predictions (epistemic uncertainty) enabled identifying predictions associated with lower and higher error.

**5. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.

**6. [EVORA: Deep Evidential Traversability Learning for Risk-Aware Off-Road Autonomy](https://openalex.org/W4400877442)**

> For uncertainty quantification, we efficiently model both aleatoric and epistemic uncertainty by learning discrete traction distributions and probability densities of the traction predictor's latent features.

**7. [EVORA: Deep Evidential Traversability Learning for Risk-Aware Off-Road Autonomy](https://openalex.org/W4400877442)**

> For risk-aware navigation, the proposed planner simulates state trajectories with the worst-case expected traction to handle aleatoric uncertainty and penalizes trajectories moving through terrain with high epistemic uncertainty.

**8. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.

**9. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> Test-time augmentation has been previously used to improve segmentation accuracy, yet not been formulated in a consistent mathematical framework.

**10. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> We compare and combine our proposed aleatoric uncertainty with model uncertainty.

**11. [WAIC, but Why? Generative Ensembles for Robust Anomaly Detection](https://openalex.org/W2913300775)**

> However, likelihood models on natural data are themselves susceptible to OoD errors, and even assign large likelihoods to samples from other datasets.

**12. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> We introduce a set of quantitative criteria to capture different uncertainty aspects and then use these criteria to compare MC-dropout, Deep Ensembles, and bootstrapping, both theoretically in a unified framework that separates aleatoric/epistemic uncertainty and experimentally on public data sets.

**13. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> Our analysis leads to a better understanding of the role of aleatoric/epistemic uncertainty, also in relation to the target data set features, and highlights the challenge posed by out-of-domain uncertainty.

**14. [To Believe or Not to Believe Your LLM](https://openalex.org/W4399424882)**

> We simultaneously consider both epistemic and aleatoric uncertainties, where the former comes from the lack of knowledge about the ground truth (such as about facts or the language), and the latter comes from irreducible randomness (such as multiple possible answers).

**15. [To Believe or Not to Believe Your LLM](https://openalex.org/W4399424882)**

> In particular, we derive an information-theoretic metric that allows to reliably detect when only epistemic uncertainty is large, in which case the output of the model is unreliable.

**16. [Probabilistic Integration: A Role in Statistical Computation?](https://openalex.org/W2767409068)**

> A research frontier has emerged in scientific computation, wherein discretisation error is regarded as a source of epistemic uncertainty that can be modelled.

**17. [Probabilistic Integration: A Role in Statistical Computation?](https://openalex.org/W2767409068)**

> Our focus is on numerical integration, where a probabilistic integrator is equipped with a full distribution over its output that reflects the fact that the integrand has been discretised.

**18. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.

**19. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We also propose a simple, scaling-based calibration method that preforms as well as much more complex ones.

**20. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.
