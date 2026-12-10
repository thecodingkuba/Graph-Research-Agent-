# Which assumptions and experiments separate aleatoric and epistemic uncertainty in predictions?

## Findings

“In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.” [W3014596384](https://openalex.org/W3014596384)

“A research frontier has emerged in scientific computation, wherein discretisation error is regarded as a source of epistemic uncertainty that can be modelled.” [W2767409068](https://openalex.org/W2767409068)

“Our focus is on numerical integration, where a probabilistic integrator is equipped with a full distribution over its output that reflects the fact that the integrand has been discretised.” [W2767409068](https://openalex.org/W2767409068)

“For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.” [W3183048323](https://openalex.org/W3183048323)

“For uncertainty quantification, we efficiently model both aleatoric and epistemic uncertainty by learning discrete traction distributions and probability densities of the traction predictor's latent features.” [W4400877442](https://openalex.org/W4400877442)

## Research directions

Compare test-time augmentation with no augmentation, measuring comparison of segmentation output quality with and without augmentation techniques to capture aleatoric uncertainty. [W4319074048](https://openalex.org/W4319074048) [W2887976372](https://openalex.org/W2887976372)

Compare probabilistic integration with non-probabilistic integration, measuring comparison of integration results with and without uncertainty quantification. [W3014596384](https://openalex.org/W3014596384) [W2767409068](https://openalex.org/W2767409068)

## Open questions

- What are the specific assumptions that differentiate aleatoric and epistemic uncertainties in deep learning models?
- How do the methods proposed in EVORA handle both aleatoric and epistemic uncertainties in off-road autonomy?

## Source excerpts

**1. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.

**2. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**3. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.

**4. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> We additionally propose a test-time augmentation-based aleatoric uncertainty to analyze the effect of different transformations of the input image on the segmentation output.

**5. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> We compare and combine our proposed aleatoric uncertainty with model uncertainty.

**6. [Probabilistic Integration: A Role in Statistical Computation?](https://openalex.org/W2767409068)**

> A research frontier has emerged in scientific computation, wherein discretisation error is regarded as a source of epistemic uncertainty that can be modelled.

**7. [Probabilistic Integration: A Role in Statistical Computation?](https://openalex.org/W2767409068)**

> Our focus is on numerical integration, where a probabilistic integrator is equipped with a full distribution over its output that reflects the fact that the integrand has been discretised.

**8. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> We introduce a set of quantitative criteria to capture different uncertainty aspects and then use these criteria to compare MC-dropout, Deep Ensembles, and bootstrapping, both theoretically in a unified framework that separates aleatoric/epistemic uncertainty and experimentally on public data sets.

**9. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> In this paper, we quantitatively compare scalable techniques for uncertainty estimation in GCNNs.

**10. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.

**11. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Moreover, uncertainty estimation in predictions (epistemic uncertainty) enabled identifying predictions associated with lower and higher error.

**12. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**13. [EVORA: Deep Evidential Traversability Learning for Risk-Aware Off-Road Autonomy](https://openalex.org/W4400877442)**

> For uncertainty quantification, we efficiently model both aleatoric and epistemic uncertainty by learning discrete traction distributions and probability densities of the traction predictor's latent features.

**14. [EVORA: Deep Evidential Traversability Learning for Risk-Aware Off-Road Autonomy](https://openalex.org/W4400877442)**

> For risk-aware navigation, the proposed planner simulates state trajectories with the worst-case expected traction to handle aleatoric uncertainty and penalizes trajectories moving through terrain with high epistemic uncertainty.

**15. [Monte Carlo Gradient Estimation in Machine Learning](https://openalex.org/W2955497741)**

> We explore three strategies--the pathwise, score function, and measure-valued gradient estimators--exploring their historical development, derivation, and underlying assumptions.

**16. [Monte Carlo Gradient Estimation in Machine Learning](https://openalex.org/W2955497741)**

> Wherever Monte Carlo gradient estimators have been derived and deployed in the past, important advances have followed.

**17. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.

**18. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> Diagnostic experiments quantify reasons softmax confidence can fail, finding that extrapolations are less to blame than overlap between training and OOD data in final-layer representations.
