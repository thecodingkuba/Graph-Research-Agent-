# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.” [W2788907134](https://openalex.org/W2788907134)

“In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.” [W3014596384](https://openalex.org/W3014596384)

“Learning and estimating confidence in what has been learned appear to be two intimately related abilities, suggesting that they arise from a single inference process.” [W580437509](https://openalex.org/W580437509)

“Accordingly, considering sources of uncertainty leads to better-informed validations, more reliable predictions and more realistic expectations of the entire workflow.” [W3131613240](https://openalex.org/W3131613240)

## Research directions

Compare Prior Networks (PNs) with Non-Bayesian methods, measuring PNs are able to distinguish between data and distributional uncertainty in experiments on synthetic and MNIST and CIFAR-10 data. [W2788907134](https://openalex.org/W2788907134) [W3014596384](https://openalex.org/W3014596384)

Compare Exploration strategies with None, measuring 'Hidden state' exploration motivates agents to sample unambiguous observations to accurately infer the (hidden) state of the world, while 'm. [W2892266804](https://openalex.org/W2892266804)

## Open questions

- What are the specific sources of uncertainty in the model of carcinogenic potency predictions for N-Nitroso impurities in pharmaceuticals?
- How does the robustness of molecular property predictions change when considering different sources of uncertainty?

## Source excerpts

**1. [Predictive Uncertainty Estimation via Prior Networks](https://openalex.org/W2788907134)**

> Experiments on synthetic and MNIST and CIFAR-10 data show that unlike previous non-Bayesian methods PNs are able to distinguish between data and distributional uncertainty.

**2. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> Diagnostic experiments quantify reasons softmax confidence can fail, finding that extrapolations are less to blame than overlap between training and OOD data in final-layer representations.

**3. [Understanding Softmax Confidence and Uncertainty](https://openalex.org/W3167724130)**

> It describes why low-dimensional intuitions about softmax confidence are misleading.

**4. [Deep-IRT: Make Deep Learning Based Knowledge Tracing Explainable Using Item Response Theory](https://openalex.org/W2941898411)**

> Then, we use the IRT model to estimate the probability that a student will answer an item correctly using the estimated student ability and the item difficulty.

**5. [Deep-IRT: Make Deep Learning Based Knowledge Tracing Explainable Using Item Response Theory](https://openalex.org/W2941898411)**

> Experiments show that the Deep-IRT model retains the performance of the DKVMN model, while it provides a direct psychological interpretation of both students and items.

**6. [Computational mechanisms of curiosity and goal-directed exploration](https://openalex.org/W2892266804)**

> 'Hidden state' exploration motivates agents to sample unambiguous observations to accurately infer the (hidden) state of the world.

**7. [Computational mechanisms of curiosity and goal-directed exploration](https://openalex.org/W2892266804)**

> Conversely, 'model parameter' exploration, compels agents to sample outcomes associated with high uncertainty, if they are informative for their representation of the task structure.

**8. [Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods](https://openalex.org/W3014596384)**

> In particular, this includes the importance of distinguishing between (at least) two different types of uncertainty, often referred to as aleatoric and epistemic.

**9. [How to measure uncertainty in uncertainty sampling for active learning](https://openalex.org/W3173017111)**

> In particular, some of these measures seek to distinguish different sources and to separate different types of uncertainty, such as the reducible (epistemic) and the irreducible (aleatoric) part of the total uncertainty in a prediction.

**10. [A survey of uncertainty in deep neural networks](https://openalex.org/W3183048323)**

> For that, a comprehensive introduction to the most crucial sources of uncertainty is given and their separation into reducible model uncertainty and irreducible data uncertainty is presented.

**11. [Evaluating and Calibrating Uncertainty Prediction in Regression Tasks](https://openalex.org/W2947216528)**

> We show that the existing definition for the calibration of regression uncertainty has severe limitations in distinguishing informative from non-informative uncertainty predictions.

**12. [Explainable uncertainty quantifications for deep learning-based molecular property prediction](https://openalex.org/W4319074048)**

> Our experiments suggest that atomic uncertainty can detect unseen chemical structures and identify chemical species whose data are potentially associated with significant noise.

**13. [State estimation of a physical system with unknown governing equations](https://openalex.org/W4387540966)**

> Traditional state-estimation techniques rely on strong assumptions about the form of uncertainty in mathematical models, typically that it manifests as an additive stochastic perturbation or is parametric in nature3.

**14. [The Sense of Confidence during Probabilistic Learning: A Normative Account](https://openalex.org/W580437509)**

> Learning in a stochastic environment consists of estimating a model from a limited amount of noisy data, and is therefore inherently uncertain.

**15. [The Sense of Confidence during Probabilistic Learning: A Normative Account](https://openalex.org/W580437509)**

> Learning and estimating confidence in what has been learned appear to be two intimately related abilities, suggesting that they arise from a single inference process.

**16. [Quantum-Mechanical Approach to Predicting the Carcinogenic Potency of N -Nitroso Impurities in Pharmaceuticals](https://openalex.org/W4319293710)**

> The model distinguishes compounds in three potency categories with 77% accuracy in external testing, which surpasses the reproducibility of rodent cancer bioassays and constraints imposed by limited (high-quality) data.

**17. [Quantum-Mechanical Approach to Predicting the Carcinogenic Potency of N -Nitroso Impurities in Pharmaceuticals](https://openalex.org/W4319293710)**

> The robustness of predictions for more complex pharmaceuticals is maximized by capturing key SARs using quantum mechanics, that is, by hinging the model on the underlying chemistry versus chemicals in the training set.

**18. [Assigning confidence to molecular property prediction](https://openalex.org/W3131613240)**

> Accordingly, the explosive rise of data-driven techniques raises an important question: What confidence can be assigned to molecular property predictions and what techniques can be used?

**19. [Assigning confidence to molecular property prediction](https://openalex.org/W3131613240)**

> Accordingly, considering sources of uncertainty leads to better-informed validations, more reliable predictions and more realistic expectations of the entire workflow.
