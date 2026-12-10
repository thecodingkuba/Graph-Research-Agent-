# Which assumptions and experiments separate aleatoric and epistemic uncertainty in predictions?

## Findings

“Different actions might be taken depending on the source of the uncertainty so it is important to be able to distinguish between them.” [W2788907134](https://openalex.org/W2788907134)

“In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.” [W3014596384](https://openalex.org/W3014596384)

“This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.” [W3167724130](https://openalex.org/W3167724130)

“For molecular applications, we devised a Bayesian graph convolutional network (GCN) and evaluated its performance for molecular property predictions.” [W2963613699](https://openalex.org/W2963613699)

“The modeling of these uncertainties based on deterministic neural networks, Bayesian neural networks, ensemble of neural networks, and test-time data augmentation approaches is introduced and different branches of these fields as well as the latest developments are discussed.” [W4287083725](https://openalex.org/W4287083725)

## Research directions

Compare Bayesian graph convolutional network with traditional deterministic neural network, measuring reliable prediction of molecular properties with uncertainty quantification. [W2963613699](https://openalex.org/W2963613699)

Compare test-time augmentation with no augmentation, measuring analysis of the effect of different transformations of the input image on the segmentation output. [W2887976372](https://openalex.org/W2887976372)

## Open questions

- What are the specific biases identified in softmax confidence that encourage it to correlate with epistemic uncertainty?
- How does the Bayesian approach estimate uncertainty in a statistically principled way through sampling from the posterior distribution?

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

**12. [A Survey of Uncertainty in Deep Neural Networks](https://openalex.org/W4287083725)**

> A comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and not reducible data uncertainty is presented.

**13. [A Survey of Uncertainty in Deep Neural Networks](https://openalex.org/W4287083725)**

> The modeling of these uncertainties based on deterministic neural networks, Bayesian neural networks, ensemble of neural networks, and test-time data augmentation approaches is introduced and different branches of these fields as well as the latest developments are discussed.

**14. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.

**15. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Moreover, uncertainty estimation in predictions (epistemic uncertainty) enabled identifying predictions associated with lower and higher error.

**16. [Bayesian semi-supervised learning for uncertainty-calibrated prediction of molecular properties and active learning](https://openalex.org/W2911789160)**

> Semi-supervised learning disentangles representation learning and regression, keeping uncertainty estimates accurate in the low data limit and allowing the model to start active learning from a small initial pool of training data.

**17. [Bayesian semi-supervised learning for uncertainty-calibrated prediction of molecular properties and active learning](https://openalex.org/W2911789160)**

> The Bayesian approach estimates uncertainty in a statistically principled way through sampling from the posterior distribution.

**18. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**19. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> Additionally, the practical limitations of uncertainty quantification methods in neural networks for mission- and safety-critical real world applications are discussed and an outlook on the next steps towards a broader usage of such methods is given.

**20. [Generating with Confidence: Uncertainty Quantification for Black-box Large Language Models](https://openalex.org/W4378945636)**

> We first differentiate *uncertainty* vs *confidence*: the former refers to the ``dispersion'' of the potential predictions for a fixed input, and the latter refers to the confidence on a particular prediction/generation.

**21. [Generating with Confidence: Uncertainty Quantification for Black-box Large Language Models](https://openalex.org/W4378945636)**

> We then propose and compare several confidence/uncertainty measures, applying them to *selective NLG* where unreliable results could either be ignored or yielded for further assessment.

**22. [A General Framework for Uncertainty Estimation in Deep Learning](https://openalex.org/W2956805085)**

> Current approaches for uncertainty estimation of neural networks require changes to the network and optimization process, typically ignore prior knowledge about the data, and tend to make over-simplifying assumptions which underestimate uncertainty.
