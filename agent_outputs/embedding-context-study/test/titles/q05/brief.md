# Which assumptions and experiments separate aleatoric and epistemic uncertainty in predictions?

## Findings

“In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.” [W3014596384](https://openalex.org/W3014596384)

“For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.” [W3183048323](https://openalex.org/W3183048323)

“We introduce a set of quantitative criteria to capture different uncertainty aspects and then use these criteria to compare MC-dropout, Deep Ensembles, and bootstrapping, both theoretically in a unified framework that separates aleatoric/epistemic uncertainty and experimentally on public data sets.” [W3014339631](https://openalex.org/W3014339631)

“Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.” [W4310222865](https://openalex.org/W4310222865)

“A comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and not reducible data uncertainty is presented.” [W4287083725](https://openalex.org/W4287083725)

## Research directions

Compare EVORA with Approximately optimal decision boundary structure and filtering effects of deep networks, measuring Softmax confidence correlates with epistemic uncertainty, and extrapolations are less to blame than overlap between training and OOD data in. [W3167724130](https://openalex.org/W3167724130)

Compare Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction with MC-dropout, Deep Ensembles, and bootstrapping, measuring Quantitative comparison of scalable techniques for uncertainty estimation in GCNNs. [W3014339631](https://openalex.org/W3014339631)

## Open questions

- What are the specific reasons for the correlation between softmax confidence and epistemic uncertainty?
- How does the overlap between training and OOD data in final-layer representations affect the extrapolations in softmax confidence?

## Source excerpts

**1. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.

**2. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In this paper, we provide an introduction to the topic of uncertainty in machine learning as well as an overview of attempts so far at handling uncertainty in general and formalizing this distinction in particular.

**3. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> This paper investigates this contradiction, identifying two implicit biases that do encourage softmax confidence to correlate with epistemic uncertainty: 1) Approximately optimal decision boundary structure, and 2) Filtering effects of deep networks.

**4. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> Diagnostic experiments quantify reasons softmax confidence can fail, finding that extrapolations are less to blame than overlap between training and OOD data in final-layer representations.

**5. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**6. [EVORA: Deep Evidential Traversability Learning for Risk-Aware Off-Road Autonomy](https://openalex.org/W4400877442)**

> For uncertainty quantification, we efficiently model both aleatoric and epistemic uncertainty by learning discrete traction distributions and probability densities of the traction predictor's latent features.

**7. [EVORA: Deep Evidential Traversability Learning for Risk-Aware Off-Road Autonomy](https://openalex.org/W4400877442)**

> Leveraging evidential deep learning, we parameterize Dirichlet distributions with the network outputs and propose a novel uncertainty-aware squared Earth Mover's Distance loss with a closed-form expression that improves learning accuracy and navigation performance.

**8. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> We introduce a set of quantitative criteria to capture different uncertainty aspects and then use these criteria to compare MC-dropout, Deep Ensembles, and bootstrapping, both theoretically in a unified framework that separates aleatoric/epistemic uncertainty and experimentally on public data sets.

**9. [Evaluating Scalable Uncertainty Estimation Methods for Deep Learning-Based Molecular Property Prediction](https://openalex.org/W3014339631)**

> In this paper, we quantitatively compare scalable techniques for uncertainty estimation in GCNNs.

**10. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Experimental variability (aleatoric uncertainty) of all historical Novartis in vitro clearance experiments was analyzed.

**11. [Multispecies Machine Learning Predictions of In Vitro Intrinsic Clearance with Uncertainty Quantification Analyses](https://openalex.org/W4310222865)**

> Moreover, uncertainty estimation in predictions (epistemic uncertainty) enabled identifying predictions associated with lower and higher error.

**12. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> This method can capture aleatoric and epistemic uncertainties separately and attribute the uncertainties to atoms present in the molecule.

**13. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> Our experiments suggest that atomic uncertainty can detect unseen chemical structures and identify chemical species whose data are potentially associated with significant noise.

**14. [A Survey of Uncertainty in Deep Neural Networks](https://openalex.org/W4287083725)**

> A comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and not reducible data uncertainty is presented.

**15. [A Survey of Uncertainty in Deep Neural Networks](https://openalex.org/W4287083725)**

> The modeling of these uncertainties based on deterministic neural networks, Bayesian neural networks, ensemble of neural networks, and test-time data augmentation approaches is introduced and different branches of these fields as well as the latest developments are discussed.
