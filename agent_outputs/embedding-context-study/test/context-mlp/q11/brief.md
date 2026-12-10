# Which estimators compare policies from observational interaction logs, and what assumptions can fail?

## Findings

“We propose Uncertainty Weighted Actor-Critic (UWAC), an algorithm that detects OOD state-action pairs and down-weights their contribution in the training objectives accordingly.” [W3170059879](https://openalex.org/W3170059879)

“In this work, we develop Deep End-to-end Causal Inference (DECI), a single flow-based non-linear additive noise model that takes in observational data and can perform both causal discovery and inference, including conditional average treatment effect (CATE) estimation.” [W4225434639](https://openalex.org/W4225434639)

“In particular, we propose a new variant of PG methods for infinite-horizon problems that uses a random rollout horizon for the Monte Carlo estimation of the policy gradient.” [W3109546547](https://openalex.org/W3109546547)

“As we show empirically, the VAE objective can lead to overly simplified representations which fail to use the network's entire modeling capacity.” [W1779483307](https://openalex.org/W1779483307)

“In contrast to off-policy algorithms based on Importance Sampling which re-weight data, CF-GPS leverages a model to explicitly consider alternative outcomes, allowing the algorithm to make better use of experience data.” [W2900677074](https://openalex.org/W2900677074)

## Research directions

Compare Importance Weighted Autoencoder (IWAE) with Vanilla Variational Autoencoder (VAE), measuring Improved model capacity and tighter log-likelihood lower bound. [W1779483307](https://openalex.org/W1779483307)

Compare Counterfactually-Guided Policy Search (CF-GPS) with Off-policy algorithms based on Importance Sampling, measuring Better use of experience data and counterfactual evaluation. [W2900677074](https://openalex.org/W2900677074)

## Open questions

- What are the theoretical guarantees for the effectiveness of the proposed estimators in the context of offline reinforcement learning?
- How do the proposed estimators handle the issue of degeneracy in particle filters?

## Source excerpts

**1. [Uncertainty Weighted Actor-Critic for Offline Reinforcement Learning](https://openalex.org/W3170059879)**

> We propose Uncertainty Weighted Actor-Critic (UWAC), an algorithm that detects OOD state-action pairs and down-weights their contribution in the training objectives accordingly.

**2. [Uncertainty Weighted Actor-Critic for Offline Reinforcement Learning](https://openalex.org/W3170059879)**

> Implementation-wise, we adopt a practical and effective dropout-based uncertainty estimation method that introduces very little overhead over existing RL algorithms.

**3. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> To enhance generalization in the offline setting, we present Random Ensemble Mixture (REM), a robust Q-learning algorithm that enforces optimal Bellman consistency on random convex combinations of multiple Q-value estimates.

**4. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> Offline REM trained on the DQN replay dataset surpasses strong RL baselines.

**5. [Deep End-to-end Causal Inference](https://openalex.org/W4225434639)**

> In this work, we develop Deep End-to-end Causal Inference (DECI), a single flow-based non-linear additive noise model that takes in observational data and can perform both causal discovery and inference, including conditional average treatment effect (CATE) estimation.

**6. [Deep End-to-end Causal Inference](https://openalex.org/W4225434639)**

> We provide a theoretical guarantee that DECI can recover the ground truth causal graph under standard causal discovery assumptions.

**7. [Global Convergence of Policy Gradient Methods to (Almost) Locally Optimal Policies](https://openalex.org/W3109546547)**

> In particular, we propose a new variant of PG methods for infinite-horizon problems that uses a random rollout horizon for the Monte Carlo estimation of the policy gradient.

**8. [Global Convergence of Policy Gradient Methods to (Almost) Locally Optimal Policies](https://openalex.org/W3109546547)**

> More interestingly, this modified algorithm is shown to be able to escape saddle points under mild assumptions on the reward functions and the policy parameterization of the reinforcement learning (RL) problem.

**9. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> However, existing hyperparameter selection methods for offline RL break the offline assumption by evaluating policies corresponding to each hyperparameter setting in the environment.

**10. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.

**11. [Importance Weighted Autoencoders](https://openalex.org/W1779483307)**

> As we show empirically, the VAE objective can lead to overly simplified representations which fail to use the network's entire modeling capacity.

**12. [Importance Weighted Autoencoders](https://openalex.org/W1779483307)**

> We present the importance weighted autoencoder (IWAE), a generative model with the same architecture as the VAE, but which uses a strictly tighter log-likelihood lower bound derived from importance weighting.

**13. [Performance Bounds for Particle Filters Using the Optimal Proposal](https://openalex.org/W1828859704)**

> Particle filters may suffer from degeneracy of the particle weights.

**14. [Performance Bounds for Particle Filters Using the Optimal Proposal](https://openalex.org/W1828859704)**

> The present article shows first that a similar result applies to particle filters using sequential importance sampling and the optimal proposal distribution and, second, that the optimal proposal yields minimal degeneracy when compared to any other proposal distribution that depends only on the previous state and the most recent observations.

**15. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.

**16. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> In contrast to off-policy algorithms based on Importance Sampling which re-weight data, CF-GPS leverages a model to explicitly consider alternative outcomes, allowing the algorithm to make better use of experience data.

**17. [Equivalence Between Policy Gradients and Soft Q-Learning](https://openalex.org/W2609650878)**

> A partial explanation may be that $Q$-learning methods are secretly implementing policy gradient updates: we show that there is a precise equivalence between $Q$-learning and policy gradient methods in the setting of entropy-regularized reinforcement learning, that "soft" (entropy-regularized) $Q$-learning is exactly equivalent to a policy gradient method.

**18. [Equivalence Between Policy Gradients and Soft Q-Learning](https://openalex.org/W2609650878)**

> $Q$-learning methods can be effective and sample-efficient when they work, however, it is not well-understood why they work, since empirically, the $Q$-values they estimate are very inaccurate.
