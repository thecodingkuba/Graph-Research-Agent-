# Which assumptions and experiments separate aleatoric and epistemic uncertainty in predictions?

## Findings

“In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.” [W3014596384](https://openalex.org/W3014596384)

“This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.” [W4319074048](https://openalex.org/W4319074048)

“Decomposition of the predictive uncertainty into model- and data-driven uncertainties allows us to elucidate the source of errors for further improvements.” [W2963613699](https://openalex.org/W2963613699)

“The result of log P prediction illustrates that data noise affects the data-driven uncertainty more significantly than the model-driven one.” [W2963613699](https://openalex.org/W2963613699)

“squamous cell carcinoma and show that high-confidence predictions outperform predictions without uncertainty, in both cross-validation and testing on two large external datasets spanning multiple institutions.” [W4308149258](https://openalex.org/W4308149258)

## Research directions

Compare Prior Networks with Non-Bayesian methods, measuring Distinguish between data and distributional uncertainty in predictions. [W2951268343](https://openalex.org/W2951268343) [W2788907134](https://openalex.org/W2788907134)

Compare Bayesian Graph Convolutional Network with Non-Bayesian methods, measuring Decompose predictive uncertainty into model-driven and data-driven uncertainties. [W2963613699](https://openalex.org/W2963613699)

## Open questions

- What are the specific conditions under which the decomposition of predictive uncertainty into model-driven and data-driven uncertainties is more effective?
- How does the use of test-time augmentation affect the estimation of aleatoric uncertainty in medical image segmentation tasks?

## Source excerpts

**1. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.

**2. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**3. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.

**4. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> Diagnostic experiments quantify reasons softmax confidence can fail, finding that extrapolations are less to blame than overlap between training and OOD data in final-layer representations.

**5. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.

**6. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> Our experiments suggest that atomic uncertainty can detect unseen chemical structures and identify chemical species whose data are potentially associated with significant noise.

**7. [Order Under Uncertainty: Robust Differential Expression Analysis Using Probabilistic Models for Pseudotime Inference](https://openalex.org/W2951268343)**

> We use probabilistic modelling techniques to quantify pseudotime uncertainty and propagate this into downstream differential expression analysis.

**8. [Order Under Uncertainty: Robust Differential Expression Analysis Using Probabilistic Models for Pseudotime Inference](https://openalex.org/W2951268343)**

> We demonstrate that reliance on a point estimate of pseudotime can lead to inflated false discovery rates and that probabilistic approaches provide greater robustness and measures of the temporal resolution that can be obtained from pseudotime inference.

**9. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.

**10. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Different actions might be taken depending on the source of the uncertainty so it is important to be able to distinguish between them.

**11. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**12. [A Bayesian graph convolutional network for reliable prediction of molecular properties with uncertainty quantification](https://openalex.org/W2963613699)**

> Decomposition of the predictive uncertainty into model- and data-driven uncertainties allows us to elucidate the source of errors for further improvements.

**13. [A Bayesian graph convolutional network for reliable prediction of molecular properties with uncertainty quantification](https://openalex.org/W2963613699)**

> The result of log P prediction illustrates that data noise affects the data-driven uncertainty more significantly than the model-driven one.

**14. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> In this work, we analyze these different types of uncertainties for CNN-based 2D and 3D medical image segmentation tasks at both pixel level and structure level.

**15. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> We additionally propose a test-time augmentation-based aleatoric uncertainty to analyze the effect of different transformations of the input image on the segmentation output.

**16. [Generating with Confidence: Uncertainty Quantification for Black-box Large Language Models](https://openalex.org/W4378945636)**

> We first differentiate *uncertainty* vs *confidence*: the former refers to the ``dispersion'' of the potential predictions for a fixed input, and the latter refers to the confidence on a particular prediction/generation.

**17. [Generating with Confidence: Uncertainty Quantification for Black-box Large Language Models](https://openalex.org/W4378945636)**

> We then propose and compare several confidence/uncertainty measures, applying them to *selective NLG* where unreliable results could either be ignored or yielded for further assessment.

**18. [Uncertainty Estimation and Quantification for LLMs: A Simple Supervised Approach](https://openalex.org/W4395484085)**

> We distinguish the uncertainty estimation task from the uncertainty calibration task and show that better uncertainty estimation leads to better calibration performance.

**19. [Uncertainty Estimation and Quantification for LLMs: A Simple Supervised Approach](https://openalex.org/W4395484085)**

> Furthermore, our method is easy to implement and adaptable to different levels of model accessibility including black box, grey box, and white box.

**20. [Uncertainty-informed deep learning models enable high-confidence predictions for digital histopathology](https://openalex.org/W4308149258)**

> squamous cell carcinoma and show that high-confidence predictions outperform predictions without uncertainty, in both cross-validation and testing on two large external datasets spanning multiple institutions.

**21. [Uncertainty-informed deep learning models enable high-confidence predictions for digital histopathology](https://openalex.org/W4308149258)**

> Furthermore, we show that uncertainty thresholding remains reliable in the setting of domain shift, with accurate high-confidence predictions of adenocarcinoma vs.
