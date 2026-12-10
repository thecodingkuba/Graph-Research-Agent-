# Which estimators compare policies from observational interaction logs, and what assumptions can fail?

## Findings

“It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.” [W2900677074](https://openalex.org/W2900677074)

“In contrast to off-policy algorithms based on Importance Sampling which re-weight data, CF-GPS leverages a model to explicitly consider alternative outcomes, allowing the algorithm to make better use of experience data.” [W2900677074](https://openalex.org/W2900677074)

“However, existing hyperparameter selection methods for offline RL break the offline assumption by evaluating policies corresponding to each hyperparameter setting in the environment.” [W4287714048](https://openalex.org/W4287714048)

“Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.” [W4287714048](https://openalex.org/W4287714048)

“Policy gradient methods have enjoyed great success in deep reinforcement learning but suffer from high variance of gradient estimates.” [W2786303200](https://openalex.org/W2786303200)

## Research directions

Compare Uncertainty Weighted Actor-Critic (UWAC) with existing hyperparameter selection methods, measuring reliably rank policies across hyperparameter choices, and choose policies which are close to the best policy in the set. [W3170059879](https://openalex.org/W3170059879) [W4287714048](https://openalex.org/W4287714048)

Compare Random Ensemble Mixture (REM) with strong RL baselines, measuring surpass strong RL baselines. [W3009584650](https://openalex.org/W3009584650)

## Open questions

- What are the specific assumptions that can fail when using Importance Sampling for off-policy evaluation?
- How does the high variance problem in policy gradient methods affect the performance in problems with long horizons or high-dimensional action spaces?

## Source excerpts

**1. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.

**2. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> In contrast to off-policy algorithms based on Importance Sampling which re-weight data, CF-GPS leverages a model to explicitly consider alternative outcomes, allowing the algorithm to make better use of experience data.

**3. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> On the one hand, this shows why the curse necessarily plagues standard estimators: they work even in non-Markov models and therefore must be limited by the corresponding bound.

**4. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> On the other hand, greater efficiency is possible in certain Markovian models, and they give the first estimator achieving these much lower efficiency bounds in infinite-horizon Markov decision processes.

**5. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> To enhance generalization in the offline setting, we present Random Ensemble Mixture (REM), a robust Q-learning algorithm that enforces optimal Bellman consistency on random convex combinations of multiple Q-value estimates.

**6. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> Offline REM trained on the DQN replay dataset surpasses strong RL baselines.

**7. [Uncertainty Weighted Actor-Critic for Offline Reinforcement Learning](https://openalex.org/W3170059879)**

> We propose Uncertainty Weighted Actor-Critic (UWAC), an algorithm that detects OOD state-action pairs and down-weights their contribution in the training objectives accordingly.

**8. [Uncertainty Weighted Actor-Critic for Offline Reinforcement Learning](https://openalex.org/W3170059879)**

> Implementation-wise, we adopt a practical and effective dropout-based uncertainty estimation method that introduces very little overhead over existing RL algorithms.

**9. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> However, existing hyperparameter selection methods for offline RL break the offline assumption by evaluating policies corresponding to each hyperparameter setting in the environment.

**10. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.

**11. [Equivalence Between Policy Gradients and Soft Q-Learning](https://openalex.org/W2609650878)**

> A partial explanation may be that $Q$-learning methods are secretly implementing policy gradient updates: we show that there is a precise equivalence between $Q$-learning and policy gradient methods in the setting of entropy-regularized reinforcement learning, that "soft" (entropy-regularized) $Q$-learning is exactly equivalent to a policy gradient method.

**12. [Equivalence Between Policy Gradients and Soft Q-Learning](https://openalex.org/W2609650878)**

> We also show that the equivalence holds in practical settings by constructing a $Q$-learning method that closely matches the learning dynamics of A3C without using a target network or $ε$-greedy exploration schedule.

**13. [Variance Reduction for Policy Gradient with Action-Dependent Factorized Baselines](https://openalex.org/W2786303200)**

> Policy gradient methods have enjoyed great success in deep reinforcement learning but suffer from high variance of gradient estimates.

**14. [Variance Reduction for Policy Gradient with Action-Dependent Factorized Baselines](https://openalex.org/W2786303200)**

> The high variance problem is particularly exasperated in problems with long horizons or high-dimensional action spaces.
