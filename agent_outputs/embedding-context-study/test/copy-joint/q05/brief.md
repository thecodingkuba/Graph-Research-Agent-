# Which assumptions and experiments separate aleatoric and epistemic uncertainty in predictions?

## Findings

“Different actions might be taken depending on the source of the uncertainty so it is important to be able to distinguish between them.” [W2788907134](https://openalex.org/W2788907134)

“In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.” [W3014596384](https://openalex.org/W3014596384)

“This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.” [W3167724130](https://openalex.org/W3167724130)

“This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.” [W4319074048](https://openalex.org/W4319074048)

“We introduce a set of quantitative criteria to capture different uncertainty aspects and then use these criteria to compare MC-dropout, Deep Ensembles, and bootstrapping, both theoretically in a unified framework that separates aleatoric/epistemic uncertainty and experimentally on public data sets.” [W3014339631](https://openalex.org/W3014339631)

## Research directions

Compare test-time augmentation with no test-time augmentation, measuring evaluation of the effect of different transformations of the input image on the segmentation output and estimation of a distribution of the. [W2887976372](https://openalex.org/W2887976372)

Compare Bayesian graph convolutional network with non-Bayesian graph convolutional network, measuring evaluation of the performance for molecular property predictions and elucidation of the source of errors for further improvements. [W2963613699](https://openalex.org/W2963613699)

## Open questions

- What are the specific types of transformations of the input image that have the most significant effect on the segmentation output when using test-time augmentation?
- How does the performance of a Bayesian graph convolutional network compare to that of a non-Bayesian graph convolutional network in molecular property predictions?

## Source excerpts

**1. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Different actions might be taken depending on the source of the uncertainty so it is important to be able to distinguish between them.

**2. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> This work proposes a new framework for modeling predictive uncertainty called Prior Networks (PNs) which explicitly models distributional uncertainty.

**3. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.

**4. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**5. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.

**6. [A Bayesian graph convolutional network for reliable prediction of molecular properties with uncertainty quantification](https://openalex.org/W2963613699)**

> Decomposition of the predictive uncertainty into model- and data-driven uncertainties allows us to elucidate the source of errors for further improvements.

**7. [A Bayesian graph convolutional network for reliable prediction of molecular properties with uncertainty quantification](https://openalex.org/W2963613699)**

> For molecular applications, we devised a Bayesian graph convolutional network (GCN) and evaluated its performance for molecular property predictions.

**8. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> We additionally propose a test-time augmentation-based aleatoric uncertainty to analyze the effect of different transformations of the input image on the segmentation output.

**9. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> Hence, we also propose a theoretical formulation of test-time augmentation, where a distribution of the prediction is estimated by Monte Carlo simulation with prior distributions of parameters in an image acquisition model that involves image transformations and noise.

**10. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.

**11. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We propose a new definition that escapes this caveat and an evaluation method using a simple histogram-based approach.

**12. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.

**13. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.

**14. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Moreover, uncertainty estimation in predictions (epistemic uncertainty) enabled identifying predictions associated with lower and higher error.

**15. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> We introduce a set of quantitative criteria to capture different uncertainty aspects and then use these criteria to compare MC-dropout, Deep Ensembles, and bootstrapping, both theoretically in a unified framework that separates aleatoric/epistemic uncertainty and experimentally on public data sets.

**16. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> Our analysis leads to a better understanding of the role of aleatoric/epistemic uncertainty, also in relation to the target data set features, and highlights the challenge posed by out-of-domain uncertainty.
