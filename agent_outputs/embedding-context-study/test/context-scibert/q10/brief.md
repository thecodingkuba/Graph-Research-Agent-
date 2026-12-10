# How can logged decisions estimate the value of an untried policy without deploying it?

## Findings

“methods for choosing the best policy from a set of many policies trained using different hyperparameters, given only logged data.” [W4287714048](https://openalex.org/W4287714048)

“Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.” [W4287714048](https://openalex.org/W4287714048)

“Finally, we present a deep off-policy actor-critic variant of DSPI, called DSAC, which directly learns a continuous return distribution by keeping the variance of the state-action returns within a reasonable range to address exploding and vanishing gradient problems.” [W3015082424](https://openalex.org/W3015082424)

“Most deep reinforcement learning (RL) systems are not able to learn effectively from off-policy data, especially if they cannot explore online in the environment.” [W2953981431](https://openalex.org/W2953981431)

“We prove that model-based offline RL yields ε-accuracy with a sample complexity of SCclipped⋆ (1−γ)3ε2(infinite-horizon MDPs),H4SCclipped⋆ ε2(finite-horizon MDPs), up to log factor, which is minimax optimal for the entire ε-range.” [W4392591475](https://openalex.org/W4392591475)

## Research directions

Compare Q-learning with policy gradient methods, measuring reliable ranking of policies across hyperparameter choices, and choosing policies close to the best policy in the set. [W4287714048](https://openalex.org/W4287714048) [W2609650878](https://openalex.org/W2609650878) [W2554120691](https://openalex.org/W2554120691)

Compare DSAC with other off-policy actor-critic variants, measuring addressing value estimation errors and reducing variance of state-action returns. [W3015082424](https://openalex.org/W3015082424) [W2953981431](https://openalex.org/W2953981431)

## Open questions

- How can we further improve the reliability of hyperparameter selection in offline reinforcement learning?
- What are the optimal hyperparameters for different offline RL algorithms and how do they affect the performance of the selected policies?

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

**16. [Near-Optimal Time and Sample Complexities for Solving Markov Decision Processes with a Generative Model](https://openalex.org/W2890347272)**

> In this paper we consider the problem of computing an $\epsilon$-optimal policy of a discounted Markov Decision Process (DMDP) provided we can only access its transition function through a generative sampling model that given any state-action pair samples from the transition function in $O(1)$ time.

**17. [Near-Optimal Time and Sample Complexities for Solving Markov Decision Processes with a Generative Model](https://openalex.org/W2890347272)**

> Given such a DMDP with states $\states$, actions $\actions$, discount factor $\gamma\in(0,1)$, and rewards in range $[0, 1]$ we provide an algorithm which computes an $\epsilon$-optimal policy with probability $1 - \delta$ where {\it both} the run time spent and number of sample taken is upper bounded by \[ O\left[\frac{|\cS||\cA|}{(1-\gamma)^3 \epsilon^2} \log \left(\frac{|\cS||\cA|}{(1-\gamma)\delta \epsilon} \right) \log\left(\frac{1}{(1-\gamma)\epsilon}\right)\right] ~.

**18. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> Demystifying the Curse of Horizon in Offline Reinforcement Learning in Order to Break It Offline reinforcement learning (RL), where we evaluate and learn new policies using existing off-policy data, is crucial in applications where experimentation is challenging and simulation unreliable, such as medicine.

**19. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> In “Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning,” Kallus and Uehara set out to understand these limits and when they can be broken.
