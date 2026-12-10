# Which assumptions and experiments separate aleatoric and epistemic uncertainty in predictions?

## Findings

“For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.” [W3183048323](https://openalex.org/W3183048323)

“In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.” [W3014596384](https://openalex.org/W3014596384)

“Moreover, uncertainty estimation in predictions (epistemic uncertainty) enabled identifying predictions associated with lower and higher error.” [W4310222865](https://openalex.org/W4310222865)

“Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.” [W4310222865](https://openalex.org/W4310222865)

“We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.” [W2947216528](https://openalex.org/W2947216528)

## Research directions

Compare test-time augmentation with no test-time augmentation, measuring effect on segmentation output uncertainty estimation accuracy. [W2887976372](https://openalex.org/W2887976372) [W3014596384](https://openalex.org/W3014596384)

Compare deep evidential traversability learning with no deep evidential traversability learning, measuring risk-aware navigation performance. [W4400877442](https://openalex.org/W4400877442)

## Open questions

- What are the specific transformations of the input image that affect the segmentation output uncertainty estimation accuracy with test-time augmentation?
- How does deep evidential traversability learning improve risk-aware navigation performance in off-road autonomy?

## Source excerpts

**1. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**2. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.

**3. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**4. [A General Framework for Uncertainty Estimation in Deep Learning](https://openalex.org/W2956805085)**

> Current approaches for uncertainty estimation of neural networks require changes to the network and optimization process, typically ignore prior knowledge about the data, and tend to make over-simplifying assumptions which underestimate uncertainty.

**5. [A General Framework for Uncertainty Estimation in Deep Learning](https://openalex.org/W2956805085)**

> In addition, our framework has several desirable properties: (i) it is agnostic to the network architecture and task; (ii) it does not require changes in the optimization process; (iii) it can be applied to already trained architectures.

**6. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.

**7. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Moreover, uncertainty estimation in predictions (epistemic uncertainty) enabled identifying predictions associated with lower and higher error.

**8. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.

**9. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> We introduce a set of quantitative criteria to capture different uncertainty aspects and then use these criteria to compare MC-dropout, Deep Ensembles, and bootstrapping, both theoretically in a unified framework that separates aleatoric/epistemic uncertainty and experimentally on public data sets.

**10. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> Our analysis leads to a better understanding of the role of aleatoric/epistemic uncertainty, also in relation to the target data set features, and highlights the challenge posed by out-of-domain uncertainty.

**11. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.

**12. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> Our experiments suggest that atomic uncertainty can detect unseen chemical structures and identify chemical species whose data are potentially associated with significant noise.

**13. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.

**14. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We propose a new definition that escapes this caveat and an evaluation method using a simple histogram-based approach.

**15. [EVORA: Deep Evidential Traversability Learning for Risk-Aware Off-Road Autonomy](https://openalex.org/W4400877442)**

> For uncertainty quantification, we efficiently model both aleatoric and epistemic uncertainty by learning discrete traction distributions and probability densities of the traction predictor's latent features.

**16. [EVORA: Deep Evidential Traversability Learning for Risk-Aware Off-Road Autonomy](https://openalex.org/W4400877442)**

> For risk-aware navigation, the proposed planner simulates state trajectories with the worst-case expected traction to handle aleatoric uncertainty and penalizes trajectories moving through terrain with high epistemic uncertainty.

**17. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> We additionally propose a test-time augmentation-based aleatoric uncertainty to analyze the effect of different transformations of the input image on the segmentation output.

**18. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> Hence, we also propose a theoretical formulation of test-time augmentation, where a distribution of the prediction is estimated by Monte Carlo simulation with prior distributions of parameters in an image acquisition model that involves image transformations and noise.
