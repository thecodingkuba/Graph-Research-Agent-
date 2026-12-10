# How can logged decisions estimate the value of an untried policy without deploying it?

## Findings

“methods for choosing the best policy from a set of many policies trained using different hyperparameters, given only logged data.” [W4287714048](https://openalex.org/W4287714048)

“Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.” [W4287714048](https://openalex.org/W4287714048)

“Finally, we present a deep off-policy actor-critic variant of DSPI, called DSAC, which directly learns a continuous return distribution by keeping the variance of the state-action returns within a reasonable range to address exploding and vanishing gradient problems.” [W3015082424](https://openalex.org/W3015082424)

“Most deep reinforcement learning (RL) systems are not able to learn effectively from off-policy data, especially if they cannot explore online in the environment.” [W2953981431](https://openalex.org/W2953981431)

“We prove that model-based offline RL yields ε-accuracy with a sample complexity of SCclipped⋆ (1−γ)3ε2(infinite-horizon MDPs),H4SCclipped⋆ ε2(finite-horizon MDPs), up to log factor, which is minimax optimal for the entire ε-range.” [W4392591475](https://openalex.org/W4392591475)

## Research directions

Compare Hyperparameter selection with Strong RL baselines, measuring Reliably rank policies across hyperparameter choices, choosing policies close to the best policy in the set. [W4287714048](https://openalex.org/W4287714048) [W4392591475](https://openalex.org/W4392591475)

Compare Distributional Soft Actor-Critic (DSAC) with Deep off-policy actor-critic variant, measuring Directly learn a continuous return distribution to address value estimation errors. [W3015082424](https://openalex.org/W3015082424) [W2953981431](https://openalex.org/W2953981431)

## Open questions

- How can we design provably efficient RL algorithms that incorporate function approximation?
- What are the theoretical guarantees for Deep End-to-end Causal Inference (DECI) in causal discovery and inference?

## Source excerpts

**1. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> methods for choosing the best policy from a set of many policies trained using different hyperparameters, given only logged data.

**2. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.

**3. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> Offline REM trained on the DQN replay dataset surpasses strong RL baselines.

**4. [Equivalence Between Policy Gradients and Soft Q-Learning](https://openalex.org/W2609650878)**

> A partial explanation may be that $Q$-learning methods are secretly implementing policy gradient updates: we show that there is a precise equivalence between $Q$-learning and policy gradient methods in the setting of entropy-regularized reinforcement learning, that "soft" (entropy-regularized) $Q$-learning is exactly equivalent to a policy gradient method.

**5. [Combining policy gradient and Q-learning](https://openalex.org/W2554120691)**

> This connection allows us to estimate the Q-values from the action preferences of the policy, to which we apply Q-learning updates.

**6. [Distributional Soft Actor-Critic: Off-Policy Reinforcement Learning for Addressing Value Estimation Errors](https://openalex.org/W3015082424)**

> We first discover in theory that learning a distribution function of state-action returns can effectively mitigate Q -value overestimations because it is capable of adaptively adjusting the update step size of the Q -value function.

**7. [Distributional Soft Actor-Critic: Off-Policy Reinforcement Learning for Addressing Value Estimation Errors](https://openalex.org/W3015082424)**

> Finally, we present a deep off-policy actor-critic variant of DSPI, called DSAC, which directly learns a continuous return distribution by keeping the variance of the state-action returns within a reasonable range to address exploding and vanishing gradient problems.

**8. [Way Off-Policy Batch Deep Reinforcement Learning of Implicit Human Preferences in Dialog](https://openalex.org/W2953981431)**

> Most deep reinforcement learning (RL) systems are not able to learn effectively from off-policy data, especially if they cannot explore online in the environment.

**9. [Way Off-Policy Batch Deep Reinforcement Learning of Implicit Human Preferences in Dialog](https://openalex.org/W2953981431)**

> These are critical shortcomings for applying RL to real-world problems where collecting data is expensive, and models must be tested offline before being deployed to interact with the environment -- e.g.

**10. [Settling the sample complexity of model-based offline reinforcement learning](https://openalex.org/W4392591475)**

> We demonstrate that the model-based (or “plug-in”) approach achieves minimax-optimal sample complexity without any burn-in cost for tabular Markov decision processes (MDPs).

**11. [Settling the sample complexity of model-based offline reinforcement learning](https://openalex.org/W4392591475)**

> We prove that model-based offline RL yields ε-accuracy with a sample complexity of SCclipped⋆ (1−γ)3ε2(infinite-horizon MDPs),H4SCclipped⋆ ε2(finite-horizon MDPs), up to log factor, which is minimax optimal for the entire ε-range.

**12. [Provably Efficient Reinforcement Learning with Linear Function Approximation](https://openalex.org/W2959895084)**

> As a result, a core RL question remains open: how can we design provably efficient RL algorithms that incorporate function approximation?

**13. [Provably Efficient Reinforcement Learning with Linear Function Approximation](https://openalex.org/W2959895084)**

> This question persists even in a basic setting with linear dynamics and linear rewards, for which only linear function approximation is needed.

**14. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> Learning policies on data synthesized by models can in principle quench the thirst of reinforcement learning algorithms for large amounts of real experience, which is often costly to acquire.

**15. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> Instead of de novo synthesis of data, here we assume logged, real experience and model alternative outcomes of this experience under counterfactual actions, actions that were not actually taken.

**16. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> It is also notoriously difficult because the similarity (density ratio) between observed trajectories and those generated by any new policy diminishes exponentially as the horizon grows, known as the curse of horizon, which severely limits the application of offline RL whenever horizons are moderately long or even infinite.

**17. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> On the other hand, greater efficiency is possible in certain Markovian models, and they give the first estimator achieving these much lower efficiency bounds in infinite-horizon Markov decision processes.

**18. [Deep End-to-end Causal Inference](https://openalex.org/W4225434639)**

> In this work, we develop Deep End-to-end Causal Inference (DECI), a single flow-based non-linear additive noise model that takes in observational data and can perform both causal discovery and inference, including conditional average treatment effect (CATE) estimation.

**19. [Deep End-to-end Causal Inference](https://openalex.org/W4225434639)**

> We provide a theoretical guarantee that DECI can recover the ground truth causal graph under standard causal discovery assumptions.
