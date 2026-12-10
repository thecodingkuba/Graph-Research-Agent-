# How can logged decisions estimate the value of an untried policy without deploying it?

## Findings

“methods for choosing the best policy from a set of many policies trained using different hyperparameters, given only logged data.” [W4287714048](https://openalex.org/W4287714048)

“Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.” [W4287714048](https://openalex.org/W4287714048)

“We prove that model-based offline RL yields ε-accuracy with a sample complexity of SCclipped⋆ (1−γ)3ε2(infinite-horizon MDPs),H4SCclipped⋆ ε2(finite-horizon MDPs), up to log factor, which is minimax optimal for the entire ε-range.” [W4392591475](https://openalex.org/W4392591475)

“Learning policies on data synthesized by models can in principle quench the thirst of reinforcement learning algorithms for large amounts of real experience, which is often costly to acquire.” [W2900677074](https://openalex.org/W2900677074)

“Given such a DMDP with states $\states$, actions $\actions$, discount factor $\gamma\in(0,1)$, and rewards in range $[0, 1]$ we provide an algorithm which computes an $\epsilon$-optimal policy with probability $1 - \delta$ where {\it both} the run time spent and number of sample taken is upper bounded by \[ O\left[\frac{|\cS||\cA|}{(1-\gamma)^3 \epsilon^2} \log \left(\frac{|\cS||\cA|}{(1-\gamma)\delta \epsilon} \right) \log\left(\frac{1}{(1-\gamma)\epsilon}\right)\right] ~.” [W2890347272](https://openalex.org/W2890347272)

## Research directions

Compare soft updates with on-policy algorithms, measuring reduced exploration costs and improved policy performance. [W2402108766](https://openalex.org/W2402108766)

Compare policy gradient with soft updates, measuring avoiding some exploration costs. [W2402108766](https://openalex.org/W2402108766)

## Open questions

- How can we further optimize the soft updates method to reduce exploration costs even more?
- What are the limitations of the policy gradient method when applied to off-policy data?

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

**8. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> Learning policies on data synthesized by models can in principle quench the thirst of reinforcement learning algorithms for large amounts of real experience, which is often costly to acquire.

**9. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> Instead of de novo synthesis of data, here we assume logged, real experience and model alternative outcomes of this experience under counterfactual actions, actions that were not actually taken.

**10. [Equivalence Between Policy Gradients and Soft Q-Learning](https://openalex.org/W2609650878)**

> A partial explanation may be that $Q$-learning methods are secretly implementing policy gradient updates: we show that there is a precise equivalence between $Q$-learning and policy gradient methods in the setting of entropy-regularized reinforcement learning, that "soft" (entropy-regularized) $Q$-learning is exactly equivalent to a policy gradient method.

**11. [Distributional Soft Actor-Critic: Off-Policy Reinforcement Learning for Addressing Value Estimation Errors](https://openalex.org/W3015082424)**

> This article presents a distributional soft actor-critic (DSAC) algorithm, which is an off-policy RL method for continuous control setting, to improve the policy performance by mitigating Q -value overestimations.

**12. [Near-Optimal Time and Sample Complexities for Solving Markov Decision Processes with a Generative Model](https://openalex.org/W2890347272)**

> In this paper we consider the problem of computing an $\epsilon$-optimal policy of a discounted Markov Decision Process (DMDP) provided we can only access its transition function through a generative sampling model that given any state-action pair samples from the transition function in $O(1)$ time.

**13. [Near-Optimal Time and Sample Complexities for Solving Markov Decision Processes with a Generative Model](https://openalex.org/W2890347272)**

> Given such a DMDP with states $\states$, actions $\actions$, discount factor $\gamma\in(0,1)$, and rewards in range $[0, 1]$ we provide an algorithm which computes an $\epsilon$-optimal policy with probability $1 - \delta$ where {\it both} the run time spent and number of sample taken is upper bounded by \[ O\left[\frac{|\cS||\cA|}{(1-\gamma)^3 \epsilon^2} \log \left(\frac{|\cS||\cA|}{(1-\gamma)\delta \epsilon} \right) \log\left(\frac{1}{(1-\gamma)\epsilon}\right)\right] ~.

**14. [Risk-Constrained Reinforcement Learning with Percentile Risk Criteria](https://openalex.org/W3162902207)**

> Specifically, we first derive a formula for computing the gradient of the Lagrangian function for percentile risk-constrained MDPs.

**15. [Risk-Constrained Reinforcement Learning with Percentile Risk Criteria](https://openalex.org/W3162902207)**

> Then, we devise policy gradient and actor-critic algorithms that (1) estimate such gradient, (2) update the policy in the descent direction, and (3) update the Lagrange multiplier in the ascent direction.

**16. [Taming the Noise in Reinforcement Learning via Soft Updates](https://openalex.org/W2402108766)**

> Moreover, G-learning enables the natural incorporation of prior domain knowledge, when available.

**17. [Taming the Noise in Reinforcement Learning via Soft Updates](https://openalex.org/W2402108766)**

> The stochastic nature of G-learning also makes it avoid some exploration costs, a property usually attributed only to on-policy algorithms.

**18. [AlgaeDICE: Policy Gradient from Arbitrary Experience](https://openalex.org/W2993185773)**

> We introduce a new formulation of max-return optimization that allows the problem to be re-expressed by an expectation over an arbitrary behavior-agnostic and off-policy data distribution.
