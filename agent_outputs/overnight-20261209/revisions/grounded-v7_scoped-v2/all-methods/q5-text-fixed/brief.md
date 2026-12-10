# Which assumptions and experiments separate aleatoric and epistemic uncertainty in predictions?

## Findings

“We introduce a set of quantitative criteria to capture different uncertainty aspects and then use these criteria to compare MC-dropout, Deep Ensembles, and bootstrapping, both theoretically in a unified framework that separates aleatoric/epistemic uncertainty and experimentally on public data sets.” [W3014339631](https://openalex.org/W3014339631)

“We simultaneously consider both epistemic and aleatoric uncertainties, where the former comes from the lack of knowledge about the ground truth (such as about facts or the language), and the latter comes from irreducible randomness (such as multiple possible answers).” [W4399424882](https://openalex.org/W4399424882)

“This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.” [W4319074048](https://openalex.org/W4319074048)

## Research directions

Compare Test-time augmentation with No test-time augmentation, measuring Improved segmentation accuracy. [W2887976372](https://openalex.org/W2887976372)

Compare Model uncertainty with Model uncertainty + Test-time augmentation, measuring Combined aleatoric and epistemic uncertainty estimation. [W2887976372](https://openalex.org/W2887976372)

## Open questions

- What are the specific sources of irreducible error in the dataset that affect the upper limit of accuracy in drug-likeness prediction?
- How does the combination of test-time augmentation and model uncertainty impact the separation of aleatoric and epistemic uncertainties in segmentation accuracy?

## Source excerpts

**1. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> We introduce a set of quantitative criteria to capture different uncertainty aspects and then use these criteria to compare MC-dropout, Deep Ensembles, and bootstrapping, both theoretically in a unified framework that separates aleatoric/epistemic uncertainty and experimentally on public data sets.

**2. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> In this paper, we quantitatively compare scalable techniques for uncertainty estimation in GCNNs.

**3. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.

**4. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> Diagnostic experiments quantify reasons softmax confidence can fail, finding that extrapolations are less to blame than overlap between training and OOD data in final-layer representations.

**5. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.

**6. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**7. [To Believe or Not to Believe Your LLM](https://openalex.org/W4399424882)**

> We simultaneously consider both epistemic and aleatoric uncertainties, where the former comes from the lack of knowledge about the ground truth (such as about facts or the language), and the latter comes from irreducible randomness (such as multiple possible answers).

**8. [To Believe or Not to Believe Your LLM](https://openalex.org/W4399424882)**

> In particular, we derive an information-theoretic metric that allows to reliably detect when only epistemic uncertainty is large, in which case the output of the model is unreliable.

**9. [EVORA: Deep Evidential Traversability Learning for Risk-Aware Off-Road Autonomy](https://openalex.org/W4400877442)**

> For uncertainty quantification, we efficiently model both aleatoric and epistemic uncertainty by learning discrete traction distributions and probability densities of the traction predictor's latent features.

**10. [EVORA: Deep Evidential Traversability Learning for Risk-Aware Off-Road Autonomy](https://openalex.org/W4400877442)**

> For risk-aware navigation, the proposed planner simulates state trajectories with the worst-case expected traction to handle aleatoric uncertainty and penalizes trajectories moving through terrain with high epistemic uncertainty.

**11. [Probabilistic Integration: A Role in Statistical Computation?](https://openalex.org/W2767409068)**

> A research frontier has emerged in scientific computation, wherein discretisation error is regarded as a source of epistemic uncertainty that can be modelled.

**12. [Probabilistic Integration: A Role in Statistical Computation?](https://openalex.org/W2767409068)**

> Our focus is on numerical integration, where a probabilistic integrator is equipped with a full distribution over its output that reflects the fact that the integrand has been discretised.

**13. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.

**14. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> Our experiments suggest that atomic uncertainty can detect unseen chemical structures and identify chemical species whose data are potentially associated with significant noise.

**15. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.

**16. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Moreover, uncertainty estimation in predictions (epistemic uncertainty) enabled identifying predictions associated with lower and higher error.

**17. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> Test-time augmentation has been previously used to improve segmentation accuracy, yet not been formulated in a consistent mathematical framework.

**18. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> We compare and combine our proposed aleatoric uncertainty with model uncertainty.

**19. [How to measure uncertainty in uncertainty sampling for active learning](https://openalex.org/W3173017111)**

> The predictions as well as the measures used to quantify the degree of uncertainty, such as entropy, are traditionally of a probabilistic nature.

**20. [How to measure uncertainty in uncertainty sampling for active learning](https://openalex.org/W3173017111)**

> In particular, some of these measures seek to distinguish different sources and to separate different types of uncertainty, such as the reducible (epistemic) and the irreducible (aleatoric) part of the total uncertainty in a prediction.

**21. [Uncertain deduction and conditional reasoning](https://openalex.org/W2078191819)**

> We argue that the study of "uncertain deduction" should directly ask people to assign probabilities to both premises and conclusions, and report an experiment using this method.

**22. [Uncertain deduction and conditional reasoning](https://openalex.org/W2078191819)**

> On both measures, participants perform above chance in conditional reasoning, but they do much better when statements are grouped as inferences, rather than evaluated in separate tasks.

**23. [Minimal-uncertainty prediction of general drug-likeness based on Bayesian neural networks](https://openalex.org/W3048788615)**

> Because total variance is comparable with its aleatoric contribution reflecting irreducible error inherent to the dataset (as opposed to the epistemic contribution due to the model itself), this level of accuracy is probably the upper limit achievable with the currently known collection of drugs.
