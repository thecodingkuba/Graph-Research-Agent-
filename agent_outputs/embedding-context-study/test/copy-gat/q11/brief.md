# Which estimators compare policies from observational interaction logs, and what assumptions can fail?

## Findings

“It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.” [W2900677074](https://openalex.org/W2900677074)

“In contrast to off-policy algorithms based on Importance Sampling which re-weight data, CF-GPS leverages a model to explicitly consider alternative outcomes, allowing the algorithm to make better use of experience data.” [W2900677074](https://openalex.org/W2900677074)

## Research directions

Compare CF-GPS with off-policy algorithms based on Importance Sampling, measuring better use of experience data. [W2900677074](https://openalex.org/W2900677074)

Compare Offline REM with strong RL baselines, measuring surpass. [W3009584650](https://openalex.org/W3009584650)

## Open questions

- What assumptions can fail in the estimators used for comparing policies from observational interaction logs?
- How robust are offline RL algorithms to hyperparameter choices, and what factors influence hyperparameter selection?

## Source excerpts

**1. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.

**2. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> In contrast to off-policy algorithms based on Importance Sampling which re-weight data, CF-GPS leverages a model to explicitly consider alternative outcomes, allowing the algorithm to make better use of experience data.

**3. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> To enhance generalization in the offline setting, we present Random Ensemble Mixture (REM), a robust Q-learning algorithm that enforces optimal Bellman consistency on random convex combinations of multiple Q-value estimates.

**4. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> Offline REM trained on the DQN replay dataset surpasses strong RL baselines.

**5. [Normalization of single-cell RNA-seq counts by log(x + 1) or log(1 + x)](https://openalex.org/W3134779741)**

> (c) A comparison of the naïve estimate of the expectation of log1p (red) to the Taylor approximation of the expectation of log1p (blue), with the dashed black line of slope 1 showing the asymptomatic behavior log(1+λ)≈ log(λ) While this is approximately λ when λ is large, it is close to 1 when λ is small (de L’Hospital, 1768).

**6. [Normalization of single-cell RNA-seq counts by log(x + 1) or log(1 + x)](https://openalex.org/W3134779741)**

> Figure 1b shows the fraction of cells containing at least one copy of ACE2 (Booeshaghi and Pachter, 2020).

**7. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> However, existing hyperparameter selection methods for offline RL break the offline assumption by evaluating policies corresponding to each hyperparameter setting in the environment.

**8. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.

**9. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> On the one hand, this shows why the curse necessarily plagues standard estimators: they work even in non-Markov models and therefore must be limited by the corresponding bound.

**10. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> On the other hand, greater efficiency is possible in certain Markovian models, and they give the first estimator achieving these much lower efficiency bounds in infinite-horizon Markov decision processes.

**11. [Uncertainty Weighted Actor-Critic for Offline Reinforcement Learning](https://openalex.org/W3170059879)**

> We propose Uncertainty Weighted Actor-Critic (UWAC), an algorithm that detects OOD state-action pairs and down-weights their contribution in the training objectives accordingly.

**12. [Uncertainty Weighted Actor-Critic for Offline Reinforcement Learning](https://openalex.org/W3170059879)**

> Implementation-wise, we adopt a practical and effective dropout-based uncertainty estimation method that introduces very little overhead over existing RL algorithms.

**13. [Deep Reinforcement Learning and the Deadly Triad](https://openalex.org/W2902098903)**

> Sutton and Barto (2018) identify a deadly triad of function approximation, bootstrapping, and off-policy learning.

**14. [Deep Reinforcement Learning and the Deadly Triad](https://openalex.org/W2902098903)**

> When these three properties are combined, learning can diverge with the value estimates becoming unbounded.
