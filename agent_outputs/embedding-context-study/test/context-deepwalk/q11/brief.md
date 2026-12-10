# Which estimators compare policies from observational interaction logs, and what assumptions can fail?

## Findings

“It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.” [W2900677074](https://openalex.org/W2900677074)

“In contrast to off-policy algorithms based on Importance Sampling which re-weight data, CF-GPS leverages a model to explicitly consider alternative outcomes, allowing the algorithm to make better use of experience data.” [W2900677074](https://openalex.org/W2900677074)

“In this work, we develop Deep End-to-end Causal Inference (DECI), a single flow-based non-linear additive noise model that takes in observational data and can perform both causal discovery and inference, including conditional average treatment effect (CATE) estimation.” [W4225434639](https://openalex.org/W4225434639)

“Particle filters may suffer from degeneracy of the particle weights.” [W1828859704](https://openalex.org/W1828859704)

“The present article shows first that a similar result applies to particle filters using sequential importance sampling and the optimal proposal distribution and, second, that the optimal proposal yields minimal degeneracy when compared to any other proposal distribution that depends only on the previous state and the most recent observations.” [W1828859704](https://openalex.org/W1828859704)

## Research directions

Compare Importance Weighted Autoencoders with Variance Reduction for Policy Gradient with Action-Dependent Factorized Baselines, measuring Improved representation and log-likelihood lower bound. [W1779483307](https://openalex.org/W1779483307) [W2786303200](https://openalex.org/W2786303200)

Compare Deep End-to-end Causal Inference with Variance Reduction for Policy Gradient with Action-Dependent Factorized Baselines, measuring Improved causal discovery and inference. [W4225434639](https://openalex.org/W4225434639)

## Open questions

- What assumptions can fail in the estimators used for comparing policies from observational interaction logs?
- How does the optimal proposal distribution in particle filters reduce degeneracy compared to other proposal distributions?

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

**9. [Deep End-to-end Causal Inference](https://openalex.org/W4225434639)**

> In this work, we develop Deep End-to-end Causal Inference (DECI), a single flow-based non-linear additive noise model that takes in observational data and can perform both causal discovery and inference, including conditional average treatment effect (CATE) estimation.

**10. [Deep End-to-end Causal Inference](https://openalex.org/W4225434639)**

> We provide a theoretical guarantee that DECI can recover the ground truth causal graph under standard causal discovery assumptions.

**11. [Importance Weighted Autoencoders](https://openalex.org/W1779483307)**

> As we show empirically, the VAE objective can lead to overly simplified representations which fail to use the network's entire modeling capacity.

**12. [Importance Weighted Autoencoders](https://openalex.org/W1779483307)**

> We present the importance weighted autoencoder (IWAE), a generative model with the same architecture as the VAE, but which uses a strictly tighter log-likelihood lower bound derived from importance weighting.

**13. [Variance Reduction for Policy Gradient with Action-Dependent Factorized Baselines](https://openalex.org/W2786303200)**

> To mitigate this issue, we derive a bias-free action-dependent baseline for variance reduction which fully exploits the structural form of the stochastic policy itself and does not make any additional assumptions about the MDP.

**14. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> However, existing hyperparameter selection methods for offline RL break the offline assumption by evaluating policies corresponding to each hyperparameter setting in the environment.

**15. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.

**16. [Performance Bounds for Particle Filters Using the Optimal Proposal](https://openalex.org/W1828859704)**

> Particle filters may suffer from degeneracy of the particle weights.

**17. [Performance Bounds for Particle Filters Using the Optimal Proposal](https://openalex.org/W1828859704)**

> The present article shows first that a similar result applies to particle filters using sequential importance sampling and the optimal proposal distribution and, second, that the optimal proposal yields minimal degeneracy when compared to any other proposal distribution that depends only on the previous state and the most recent observations.

**18. [Equivalence Between Policy Gradients and Soft Q-Learning](https://openalex.org/W2609650878)**

> A partial explanation may be that $Q$-learning methods are secretly implementing policy gradient updates: we show that there is a precise equivalence between $Q$-learning and policy gradient methods in the setting of entropy-regularized reinforcement learning, that "soft" (entropy-regularized) $Q$-learning is exactly equivalent to a policy gradient method.

**19. [Equivalence Between Policy Gradients and Soft Q-Learning](https://openalex.org/W2609650878)**

> We also show that the equivalence holds in practical settings by constructing a $Q$-learning method that closely matches the learning dynamics of A3C without using a target network or $ε$-greedy exploration schedule.
