# Which estimators compare policies from observational interaction logs, and what assumptions can fail?

## Findings

“In this work, we develop Deep End-to-end Causal Inference (DECI), a single flow-based non-linear additive noise model that takes in observational data and can perform both causal discovery and inference, including conditional average treatment effect (CATE) estimation.” [W4225434639](https://openalex.org/W4225434639)

“However, existing hyperparameter selection methods for offline RL break the offline assumption by evaluating policies corresponding to each hyperparameter setting in the environment.” [W4287714048](https://openalex.org/W4287714048)

## Research directions

Compare Importance Weighted Autoencoders (IWAE) with Variational Autoencoders (VAE), measuring Improved log-likelihood lower bound and more complex representations. [W1779483307](https://openalex.org/W1779483307)

Compare Hyperparameter Selection for Offline Reinforcement Learning with Online execution, measuring Evaluation of policies without online execution. [W4287714048](https://openalex.org/W4287714048)

## Open questions

- What are the specific assumptions that can fail in cross-validation for gene regulatory networks?
- How does the optimal proposal distribution in particle filters reduce degeneracy compared to other proposal distributions?

## Source excerpts

**1. [Deep End-to-end Causal Inference](https://openalex.org/W4225434639)**

> In this work, we develop Deep End-to-end Causal Inference (DECI), a single flow-based non-linear additive noise model that takes in observational data and can perform both causal discovery and inference, including conditional average treatment effect (CATE) estimation.

**2. [Deep End-to-end Causal Inference](https://openalex.org/W4225434639)**

> We provide a theoretical guarantee that DECI can recover the ground truth causal graph under standard causal discovery assumptions.

**3. [A closer look at cross-validation for assessing the accuracy of gene regulatory networks and models](https://openalex.org/W2950761565)**

> For example, random CV (RCV) assumes that a randomly selected set of samples, the test set, well represents unseen data.

**4. [A closer look at cross-validation for assessing the accuracy of gene regulatory networks and models](https://openalex.org/W2950761565)**

> This assumption doesn't hold true where samples are obtained from different experimental conditions, and the goal is to learn regulatory relationships among the genes that generalize beyond the observed conditions.

**5. [Importance Weighted Autoencoders](https://openalex.org/W1779483307)**

> As we show empirically, the VAE objective can lead to overly simplified representations which fail to use the network's entire modeling capacity.

**6. [Importance Weighted Autoencoders](https://openalex.org/W1779483307)**

> We present the importance weighted autoencoder (IWAE), a generative model with the same architecture as the VAE, but which uses a strictly tighter log-likelihood lower bound derived from importance weighting.

**7. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> However, existing hyperparameter selection methods for offline RL break the offline assumption by evaluating policies corresponding to each hyperparameter setting in the environment.

**8. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> This online execution is often infeasible and hence undermines the main aim of offline RL.

**9. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.

**10. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> In contrast to off-policy algorithms based on Importance Sampling which re-weight data, CF-GPS leverages a model to explicitly consider alternative outcomes, allowing the algorithm to make better use of experience data.

**11. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> On the one hand, this shows why the curse necessarily plagues standard estimators: they work even in non-Markov models and therefore must be limited by the corresponding bound.

**12. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> On the other hand, greater efficiency is possible in certain Markovian models, and they give the first estimator achieving these much lower efficiency bounds in infinite-horizon Markov decision processes.

**13. [Policy Agnostic RL: Offline RL and Online RL Fine-Tuning of Any Class and Backbone](https://openalex.org/W4405254492)**

> However, instantiating RL training of a new policy class often presents a different challenge: most deep RL machinery is co-developed with assumptions on the policy class and backbone, resulting in poor performance when the policy class changes.

**14. [Policy Agnostic RL: Offline RL and Online RL Fine-Tuning of Any Class and Backbone](https://openalex.org/W4405254492)**

> We build off the basic idea that a universal supervised learning loss can replace the policy improvement step in RL, as long as it is applied on "optimized" actions.

**15. [Keep Doing What Worked: Behavioral Modelling Priors for Offline Reinforcement Learning](https://openalex.org/W2995706821)**

> In practice, however, standard off-policy algorithms fail in the batch setting for continuous control.

**16. [Keep Doing What Worked: Behavioral Modelling Priors for Offline Reinforcement Learning](https://openalex.org/W2995706821)**

> Our method can be seen as an extension of recent work on batch-RL that enables stable learning from conflicting data-sources.

**17. [Performance Bounds for Particle Filters Using the Optimal Proposal](https://openalex.org/W1828859704)**

> Particle filters may suffer from degeneracy of the particle weights.

**18. [Performance Bounds for Particle Filters Using the Optimal Proposal](https://openalex.org/W1828859704)**

> The present article shows first that a similar result applies to particle filters using sequential importance sampling and the optimal proposal distribution and, second, that the optimal proposal yields minimal degeneracy when compared to any other proposal distribution that depends only on the previous state and the most recent observations.

**19. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> To enhance generalization in the offline setting, we present Random Ensemble Mixture (REM), a robust Q-learning algorithm that enforces optimal Bellman consistency on random convex combinations of multiple Q-value estimates.

**20. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> Offline REM trained on the DQN replay dataset surpasses strong RL baselines.
