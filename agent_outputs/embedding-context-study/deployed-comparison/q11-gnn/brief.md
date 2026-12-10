# Which estimators compare policies from observational interaction logs, and what assumptions can fail?

## Findings

“To enhance generalization in the offline setting, we present Random Ensemble Mixture (REM), a robust Q-learning algorithm that enforces optimal Bellman consistency on random convex combinations of multiple Q-value estimates.” [W3009584650](https://openalex.org/W3009584650)

“In practice, however, standard off-policy algorithms fail in the batch setting for continuous control.” [W2995706821](https://openalex.org/W2995706821)

“We propose Uncertainty Weighted Actor-Critic (UWAC), an algorithm that detects OOD state-action pairs and down-weights their contribution in the training objectives accordingly.” [W3170059879](https://openalex.org/W3170059879)

“To mitigate this issue, we derive a bias-free action-dependent baseline for variance reduction which fully exploits the structural form of the stochastic policy itself and does not make any additional assumptions about the MDP.” [W2786303200](https://openalex.org/W2786303200)

“However, instantiating RL training of a new policy class often presents a different challenge: most deep RL machinery is co-developed with assumptions on the policy class and backbone, resulting in poor performance when the policy class changes.” [W4405254492](https://openalex.org/W4405254492)

## Research directions

Compare Policy Agnostic RL with Online RL, measuring Improved performance when policy class changes. [W4405254492](https://openalex.org/W4405254492)

Compare Uncertainty Weighted Actor-Critic with Existing RL algorithms, measuring Reduced contribution of OOD state-action pairs. [W3170059879](https://openalex.org/W3170059879)

## Open questions

- What are the specific assumptions that fail when using existing hyperparameter selection methods for offline reinforcement learning?
- How does the implementation of Uncertainty Weighted Actor-Critic differ from existing RL algorithms in terms of overhead and performance?

## Source excerpts

**1. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> To enhance generalization in the offline setting, we present Random Ensemble Mixture (REM), a robust Q-learning algorithm that enforces optimal Bellman consistency on random convex combinations of multiple Q-value estimates.

**2. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> Offline REM trained on the DQN replay dataset surpasses strong RL baselines.

**3. [Keep Doing What Worked: Behavioral Modelling Priors for Offline Reinforcement Learning](https://openalex.org/W2995706821)**

> In practice, however, standard off-policy algorithms fail in the batch setting for continuous control.

**4. [Keep Doing What Worked: Behavioral Modelling Priors for Offline Reinforcement Learning](https://openalex.org/W2995706821)**

> Our method can be seen as an extension of recent work on batch-RL that enables stable learning from conflicting data-sources.

**5. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> However, existing hyperparameter selection methods for offline RL break the offline assumption by evaluating policies corresponding to each hyperparameter setting in the environment.

**6. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> This online execution is often infeasible and hence undermines the main aim of offline RL.

**7. [Uncertainty Weighted Actor-Critic for Offline Reinforcement Learning](https://openalex.org/W3170059879)**

> We propose Uncertainty Weighted Actor-Critic (UWAC), an algorithm that detects OOD state-action pairs and down-weights their contribution in the training objectives accordingly.

**8. [Uncertainty Weighted Actor-Critic for Offline Reinforcement Learning](https://openalex.org/W3170059879)**

> Implementation-wise, we adopt a practical and effective dropout-based uncertainty estimation method that introduces very little overhead over existing RL algorithms.

**9. [Variance Reduction for Policy Gradient with Action-Dependent Factorized Baselines](https://openalex.org/W2786303200)**

> To mitigate this issue, we derive a bias-free action-dependent baseline for variance reduction which fully exploits the structural form of the stochastic policy itself and does not make any additional assumptions about the MDP.

**10. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.

**11. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> In contrast to off-policy algorithms based on Importance Sampling which re-weight data, CF-GPS leverages a model to explicitly consider alternative outcomes, allowing the algorithm to make better use of experience data.

**12. [Policy Agnostic RL: Offline RL and Online RL Fine-Tuning of Any Class and Backbone](https://openalex.org/W4405254492)**

> However, instantiating RL training of a new policy class often presents a different challenge: most deep RL machinery is co-developed with assumptions on the policy class and backbone, resulting in poor performance when the policy class changes.

**13. [Policy Agnostic RL: Offline RL and Online RL Fine-Tuning of Any Class and Backbone](https://openalex.org/W4405254492)**

> We build off the basic idea that a universal supervised learning loss can replace the policy improvement step in RL, as long as it is applied on "optimized" actions.

**14. [Machine Learning for Fast, Quantum Mechanics-Based Approximation of Drug Lipophilicity](https://openalex.org/W4313485037)**

> This work explores a set of machine learning models (Random Forest, Lasso, XGBoost, Chemprop, and Chemprop3D) to learn calculated log P values on both a public data set and an in-house data set to obtain a computationally affordable, QM-based estimation of drug lipophilicity.
