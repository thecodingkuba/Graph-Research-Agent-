# Which estimators compare policies from observational interaction logs, and what assumptions can fail?

## Findings

“methods for choosing the best policy from a set of many policies trained using different hyperparameters, given only logged data.” [W4287714048](https://openalex.org/W4287714048)

“Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.” [W4287714048](https://openalex.org/W4287714048)

“We propose Uncertainty Weighted Actor-Critic (UWAC), an algorithm that detects OOD state-action pairs and down-weights their contribution in the training objectives accordingly.” [W3170059879](https://openalex.org/W3170059879)

“Implementation-wise, we adopt a practical and effective dropout-based uncertainty estimation method that introduces very little overhead over existing RL algorithms.” [W3170059879](https://openalex.org/W3170059879)

“More interestingly, this modified algorithm is shown to be able to escape saddle points under mild assumptions on the reward functions and the policy parameterization of the reinforcement learning (RL) problem.” [W3109546547](https://openalex.org/W3109546547)

## Research directions

Compare Uncertainty Weighted Actor-Critic (UWAC) with existing RL algorithms, measuring ability to escape saddle points under mild assumptions on the reward functions and the policy parameterization of the reinforcement learning. [W3170059879](https://openalex.org/W3170059879)

Compare Global Convergence of Policy Gradient Methods to (Almost) Locally Optimal Policies with standard PG methods, measuring ability to escape saddle points under mild assumptions on the reward functions and the policy parameterization of the reinforcement learning. [W3109546547](https://openalex.org/W3109546547)

## Open questions

- What are the specific conditions under which the proposed estimators can escape saddle points?
- How do the proposed estimators compare in terms of efficiency to standard estimators in infinite-horizon Markov decision processes?

## Source excerpts

**1. [Importance Weighted Autoencoders](https://openalex.org/W1779483307)**

> As we show empirically, the VAE objective can lead to overly simplified representations which fail to use the network's entire modeling capacity.

**2. [Importance Weighted Autoencoders](https://openalex.org/W1779483307)**

> We present the importance weighted autoencoder (IWAE), a generative model with the same architecture as the VAE, but which uses a strictly tighter log-likelihood lower bound derived from importance weighting.

**3. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> To enhance generalization in the offline setting, we present Random Ensemble Mixture (REM), a robust Q-learning algorithm that enforces optimal Bellman consistency on random convex combinations of multiple Q-value estimates.

**4. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> Offline REM trained on the DQN replay dataset surpasses strong RL baselines.

**5. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> methods for choosing the best policy from a set of many policies trained using different hyperparameters, given only logged data.

**6. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.

**7. [Uncertainty Weighted Actor-Critic for Offline Reinforcement Learning](https://openalex.org/W3170059879)**

> We propose Uncertainty Weighted Actor-Critic (UWAC), an algorithm that detects OOD state-action pairs and down-weights their contribution in the training objectives accordingly.

**8. [Uncertainty Weighted Actor-Critic for Offline Reinforcement Learning](https://openalex.org/W3170059879)**

> Implementation-wise, we adopt a practical and effective dropout-based uncertainty estimation method that introduces very little overhead over existing RL algorithms.

**9. [Global Convergence of Policy Gradient Methods to (Almost) Locally Optimal Policies](https://openalex.org/W3109546547)**

> In particular, we propose a new variant of PG methods for infinite-horizon problems that uses a random rollout horizon for the Monte Carlo estimation of the policy gradient.

**10. [Global Convergence of Policy Gradient Methods to (Almost) Locally Optimal Policies](https://openalex.org/W3109546547)**

> More interestingly, this modified algorithm is shown to be able to escape saddle points under mild assumptions on the reward functions and the policy parameterization of the reinforcement learning (RL) problem.

**11. [Variance Reduction for Policy Gradient with Action-Dependent Factorized Baselines](https://openalex.org/W2786303200)**

> To mitigate this issue, we derive a bias-free action-dependent baseline for variance reduction which fully exploits the structural form of the stochastic policy itself and does not make any additional assumptions about the MDP.

**12. [Deep End-to-end Causal Inference](https://openalex.org/W4225434639)**

> In this work, we develop Deep End-to-end Causal Inference (DECI), a single flow-based non-linear additive noise model that takes in observational data and can perform both causal discovery and inference, including conditional average treatment effect (CATE) estimation.

**13. [Deep End-to-end Causal Inference](https://openalex.org/W4225434639)**

> We provide a theoretical guarantee that DECI can recover the ground truth causal graph under standard causal discovery assumptions.

**14. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> On the one hand, this shows why the curse necessarily plagues standard estimators: they work even in non-Markov models and therefore must be limited by the corresponding bound.

**15. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> On the other hand, greater efficiency is possible in certain Markovian models, and they give the first estimator achieving these much lower efficiency bounds in infinite-horizon Markov decision processes.

**16. [Overcoming systematic errors caused by log-transformation of normalized single-cell RNA sequencing data](https://openalex.org/W2889291212)**

> We show that the log-transformation can introduce systematic errors when cells vary in sequencing coverage, leading to spurious non-zero differences in expression and artificial population structure in simulations.

**17. [Overcoming systematic errors caused by log-transformation of normalized single-cell RNA sequencing data](https://openalex.org/W2889291212)**

> We observe similar effects in real scRNA-seq data where the difference in transformed values between groups of cells is not an accurate proxy for the log-fold change.
