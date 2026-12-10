# Which estimators compare policies from observational interaction logs, and what assumptions can fail?

## Findings

“We propose Uncertainty Weighted Actor-Critic (UWAC), an algorithm that detects OOD state-action pairs and down-weights their contribution in the training objectives accordingly.” [W3170059879](https://openalex.org/W3170059879)

“In this work, we develop Deep End-to-end Causal Inference (DECI), a single flow-based non-linear additive noise model that takes in observational data and can perform both causal discovery and inference, including conditional average treatment effect (CATE) estimation.” [W4225434639](https://openalex.org/W4225434639)

## Research directions

Compare Uncertainty Weighted Actor-Critic (UWAC) with Random Ensemble Mixture (REM), measuring UWAC detects OOD state-action pairs and down-weights their contribution in the training objectives, while REM enforces optimal Bellman-consi. [W3170059879](https://openalex.org/W3170059879) [W3009584650](https://openalex.org/W3009584650)

Compare Deep End-to-end Causal Inference (DECI) with Single flow-based non-linear additive noise model, measuring DECI can perform both causal discovery and inference, including conditional average treatment effect (CATE) estimation, while the single. [W4225434639](https://openalex.org/W4225434639) [W3109546547](https://openalex.org/W3109546547)

## Open questions

- What are the specific assumptions that can fail in the use of UWAC for detecting OOD state-action pairs?
- How does DECI's approach to causal inference differ from that of the single flow-based non-linear additive noise model in terms of model architecture and performance?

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
