# Which assumptions and experiments separate aleatoric and epistemic uncertainty in predictions?

## Findings

“Different actions might be taken depending on the source of the uncertainty so it is important to be able to distinguish between them.” [W2788907134](https://openalex.org/W2788907134)

“In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.” [W3014596384](https://openalex.org/W3014596384)

“We additionally propose a test-time augmentation-based aleatoric uncertainty to analyze the effect of different transformations of the input image on the segmentation output.” [W2887976372](https://openalex.org/W2887976372)

“This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.” [W3167724130](https://openalex.org/W3167724130)

“The degree of salt concentration variability and average deviation from the macroscopic concentration remains, as yet, unknown.” [W2950447929](https://openalex.org/W2950447929)

## Research directions

Compare test-time augmentation with no test-time augmentation, measuring analysis of the effect of different transformations of the input image on the segmentation output and theoretical formulation of test-time. [W2887976372](https://openalex.org/W2887976372)

Compare decomposition of predictive uncertainty with no decomposition, measuring elucidation of the source of errors for further improvements. [W2963613699](https://openalex.org/W2963613699)

## Open questions

- What is the impact of salt concentration variability on biomolecular simulations?
- How can atomic uncertainty be used to detect unseen chemical structures and identify species associated with significant noise?

## Source excerpts

**1. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Different actions might be taken depending on the source of the uncertainty so it is important to be able to distinguish between them.

**2. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> This work proposes a new framework for modeling predictive uncertainty called Prior Networks (PNs) which explicitly models distributional uncertainty.

**3. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.

**4. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We propose a new definition that escapes this caveat and an evaluation method using a simple histogram-based approach.

**5. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.

**6. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**7. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> We additionally propose a test-time augmentation-based aleatoric uncertainty to analyze the effect of different transformations of the input image on the segmentation output.

**8. [Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks](https://openalex.org/W2887976372)**

> Hence, we also propose a theoretical formulation of test-time augmentation, where a distribution of the prediction is estimated by Monte Carlo simulation with prior distributions of parameters in an image acquisition model that involves image transformations and noise.

**9. [To Believe or Not to Believe Your LLM](https://openalex.org/W4399424882)**

> We simultaneously consider both epistemic and aleatoric uncertainties, where the former comes from the lack of knowledge about the ground truth (such as about facts or the language), and the latter comes from irreducible randomness (such as multiple possible answers).

**10. [To Believe or Not to Believe Your LLM](https://openalex.org/W4399424882)**

> In particular, we derive an information-theoretic metric that allows to reliably detect when only epistemic uncertainty is large, in which case the output of the model is unreliable.

**11. [A Survey of Uncertainty in Deep Neural Networks](https://openalex.org/W4287083725)**

> A comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and not reducible data uncertainty is presented.

**12. [A Survey of Uncertainty in Deep Neural Networks](https://openalex.org/W4287083725)**

> The modeling of these uncertainties based on deterministic neural networks, Bayesian neural networks, ensemble of neural networks, and test-time data augmentation approaches is introduced and different branches of these fields as well as the latest developments are discussed.

**13. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.

**14. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.

**15. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> Our experiments suggest that atomic uncertainty can detect unseen chemical structures and identify chemical species whose data are potentially associated with significant noise.

**16. [A Bayesian graph convolutional network for reliable prediction of molecular properties with uncertainty quantification](https://openalex.org/W2963613699)**

> Decomposition of the predictive uncertainty into model- and data-driven uncertainties allows us to elucidate the source of errors for further improvements.

**17. [A Bayesian graph convolutional network for reliable prediction of molecular properties with uncertainty quantification](https://openalex.org/W2963613699)**

> The result of log P prediction illustrates that data noise affects the data-driven uncertainty more significantly than the model-driven one.

**18. [Biomolecular Simulations under Realistic Macroscopic Salt Conditions](https://openalex.org/W2950447929)**

> The degree of salt concentration variability and average deviation from the macroscopic concentration remains, as yet, unknown.

**19. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**20. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> Additionally, the practical limitations of uncertainty quantification methods in neural networks for mission- and safety-critical real world applications are discussed and an outlook on the next steps towards a broader usage of such methods is given.
