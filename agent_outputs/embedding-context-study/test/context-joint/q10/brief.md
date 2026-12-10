# How can logged decisions estimate the value of an untried policy without deploying it?

## Findings

“Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.” [W4287714048](https://openalex.org/W4287714048)

“We prove that model-based offline RL yields ε-accuracy with a sample complexity of SCclipped⋆ (1−γ)3ε2(infinite-horizon MDPs),H4SCclipped⋆ ε2(finite-horizon MDPs), up to log factor, which is minimax optimal for the entire ε-range.” [W4392591475](https://openalex.org/W4392591475)

“A partial explanation may be that $Q$-learning methods are secretly implementing policy gradient updates: we show that there is a precise equivalence between $Q$-learning and policy gradient methods in the setting of entropy-regularized reinforcement learning, that "soft" (entropy-regularized) $Q$-learning is exactly equivalent to a policy gradient method.” [W2609650878](https://openalex.org/W2609650878)

“We first discover in theory that learning a distribution function of state-action returns can effectively mitigate Q -value overestimations because it is capable of adaptively adjusting the update step size of the Q -value function.” [W3015082424](https://openalex.org/W3015082424)

“Then, a distributional soft policy iteration (DSPI) framework is developed by embedding the return distribution function into maximum entropy RL.” [W3015082424](https://openalex.org/W3015082424)

## Research directions

Compare Hyperparameter Selection for Offline Reinforcement Learning with strong RL baselines, measuring reliable ranking of policies across hyperparameter choices, and choosing policies close to the best policy in the set. [W4287714048](https://openalex.org/W4287714048) [W3009584650](https://openalex.org/W3009584650) [W2953981431](https://openalex.org/W2953981431)

## Open questions

- How can we design provably efficient RL algorithms that incorporate function approximation?
- What are the limitations of using Importance Sampling in off-policy algorithms?

## Source excerpts

**1. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> methods for choosing the best policy from a set of many policies trained using different hyperparameters, given only logged data.

**2. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.

**3. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> Offline REM trained on the DQN replay dataset surpasses strong RL baselines.

**4. [Way Off-Policy Batch Deep Reinforcement Learning of Implicit Human Preferences in Dialog](https://openalex.org/W2953981431)**

> Most deep reinforcement learning (RL) systems are not able to learn effectively from off-policy data, especially if they cannot explore online in the environment.

**5. [Way Off-Policy Batch Deep Reinforcement Learning of Implicit Human Preferences in Dialog](https://openalex.org/W2953981431)**

> These are critical shortcomings for applying RL to real-world problems where collecting data is expensive, and models must be tested offline before being deployed to interact with the environment -- e.g.

**6. [Settling the sample complexity of model-based offline reinforcement learning](https://openalex.org/W4392591475)**

> We demonstrate that the model-based (or “plug-in”) approach achieves minimax-optimal sample complexity without any burn-in cost for tabular Markov decision processes (MDPs).

**7. [Settling the sample complexity of model-based offline reinforcement learning](https://openalex.org/W4392591475)**

> We prove that model-based offline RL yields ε-accuracy with a sample complexity of SCclipped⋆ (1−γ)3ε2(infinite-horizon MDPs),H4SCclipped⋆ ε2(finite-horizon MDPs), up to log factor, which is minimax optimal for the entire ε-range.

**8. [Provably Efficient Reinforcement Learning with Linear Function Approximation](https://openalex.org/W2959895084)**

> As a result, a core RL question remains open: how can we design provably efficient RL algorithms that incorporate function approximation?

**9. [Provably Efficient Reinforcement Learning with Linear Function Approximation](https://openalex.org/W2959895084)**

> This question persists even in a basic setting with linear dynamics and linear rewards, for which only linear function approximation is needed.

**10. [Near-Optimal Time and Sample Complexities for Solving Markov Decision Processes with a Generative Model](https://openalex.org/W2890347272)**

> In this paper we consider the problem of computing an $\epsilon$-optimal policy of a discounted Markov Decision Process (DMDP) provided we can only access its transition function through a generative sampling model that given any state-action pair samples from the transition function in $O(1)$ time.

**11. [Near-Optimal Time and Sample Complexities for Solving Markov Decision Processes with a Generative Model](https://openalex.org/W2890347272)**

> Given such a DMDP with states $\states$, actions $\actions$, discount factor $\gamma\in(0,1)$, and rewards in range $[0, 1]$ we provide an algorithm which computes an $\epsilon$-optimal policy with probability $1 - \delta$ where {\it both} the run time spent and number of sample taken is upper bounded by \[ O\left[\frac{|\cS||\cA|}{(1-\gamma)^3 \epsilon^2} \log \left(\frac{|\cS||\cA|}{(1-\gamma)\delta \epsilon} \right) \log\left(\frac{1}{(1-\gamma)\epsilon}\right)\right] ~.

**12. [Equivalence Between Policy Gradients and Soft Q-Learning](https://openalex.org/W2609650878)**

> A partial explanation may be that $Q$-learning methods are secretly implementing policy gradient updates: we show that there is a precise equivalence between $Q$-learning and policy gradient methods in the setting of entropy-regularized reinforcement learning, that "soft" (entropy-regularized) $Q$-learning is exactly equivalent to a policy gradient method.

**13. [Provably Efficient Exploration in Policy Optimization](https://openalex.org/W3034871777)**

> This paper proves that, in the problem of episodic Markov decision process with linear function approximation, unknown transition, and adversarial reward with full-information feedback, OPPO achieves $\tilde{O}(\sqrt{d^2 H^3 T} )$ regret.

**14. [On the Convergence Rates of Policy Gradient Methods](https://openalex.org/W4221157223)**

> Then we show that with geometrically increasing step sizes, a general class of policy mirror descent methods, including the natural policy gradient method and a projected Q-descent method, all enjoy a linear rate of convergence without relying on entropy or other strongly convex regularization.

**15. [Distributional Soft Actor-Critic: Off-Policy Reinforcement Learning for Addressing Value Estimation Errors](https://openalex.org/W3015082424)**

> We first discover in theory that learning a distribution function of state-action returns can effectively mitigate Q -value overestimations because it is capable of adaptively adjusting the update step size of the Q -value function.

**16. [Distributional Soft Actor-Critic: Off-Policy Reinforcement Learning for Addressing Value Estimation Errors](https://openalex.org/W3015082424)**

> Then, a distributional soft policy iteration (DSPI) framework is developed by embedding the return distribution function into maximum entropy RL.

**17. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> CF-GPS can improve on vanilla model-based RL algorithms by making use of available logged data to de-bias model predictions.

**18. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> In contrast to off-policy algorithms based on Importance Sampling which re-weight data, CF-GPS leverages a model to explicitly consider alternative outcomes, allowing the algorithm to make better use of experience data.
