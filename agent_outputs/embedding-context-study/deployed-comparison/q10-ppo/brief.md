# How can logged decisions estimate the value of an untried policy without deploying it?

## Findings

“Instead of de novo synthesis of data, here we assume logged, real experience and model alternative outcomes of this experience under counterfactual actions, actions that were not actually taken.” [W2900677074](https://openalex.org/W2900677074)

“It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.” [W2900677074](https://openalex.org/W2900677074)

## Research directions

Compare counterfactual evaluation with actual policy outcomes, measuring estimated value of untried policies. [W2900677074](https://openalex.org/W2900677074)

Compare distributional soft policy iteration with Q-value function, measuring mitigated Q-value overestimations. [W3015082424](https://openalex.org/W3015082424)

## Open questions

- How can we ensure the robustness of hyperparameter choices in offline reinforcement learning?
- What are the limitations of using generative models in solving Markov Decision Processes?

## Source excerpts

**1. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> Instead of de novo synthesis of data, here we assume logged, real experience and model alternative outcomes of this experience under counterfactual actions, actions that were not actually taken.

**2. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.

**3. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> methods for choosing the best policy from a set of many policies trained using different hyperparameters, given only logged data.

**4. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.

**5. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> Demystifying the Curse of Horizon in Offline Reinforcement Learning in Order to Break It Offline reinforcement learning (RL), where we evaluate and learn new policies using existing off-policy data, is crucial in applications where experimentation is challenging and simulation unreliable, such as medicine.

**6. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> In “Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning,” Kallus and Uehara set out to understand these limits and when they can be broken.

**7. [Distributional Soft Actor-Critic: Off-Policy Reinforcement Learning for Addressing Value Estimation Errors](https://openalex.org/W3015082424)**

> We first discover in theory that learning a distribution function of state-action returns can effectively mitigate Q -value overestimations because it is capable of adaptively adjusting the update step size of the Q -value function.

**8. [Distributional Soft Actor-Critic: Off-Policy Reinforcement Learning for Addressing Value Estimation Errors](https://openalex.org/W3015082424)**

> Then, a distributional soft policy iteration (DSPI) framework is developed by embedding the return distribution function into maximum entropy RL.

**9. [AI, Opacity, and Personal Autonomy](https://openalex.org/W4296638419)**

> Building on a causal account of transparency and opacity as well as recent work on the value of causal explanation, I formulate a moral concern for opaque algorithms that is yet to receive a systematic treatment in the literature: when such algorithms are used in life-changing decisions, they can obstruct us from effectively shaping our lives according to our goals and preferences, thus undermining our autonomy.

**10. [From Data to Optimal Decision Making: A Data-Driven, Probabilistic Machine Learning Approach to Decision Support for Patients With Sepsis](https://openalex.org/W2000658385)**

> The emergence of large-scale data integration in electronic health records (EHR) presents tremendous opportunities.

**11. [From Data to Optimal Decision Making: A Data-Driven, Probabilistic Machine Learning Approach to Decision Support for Patients With Sepsis](https://openalex.org/W2000658385)**

> We then use Partially Observable Markov Decision Process (POMDP) model to derive the optimal policy based on individual patient trajectories and we evaluate the performance of the model-derived policies in a separate test set.

**12. [Near-Optimal Time and Sample Complexities for Solving Markov Decision Processes with a Generative Model](https://openalex.org/W2890347272)**

> In this paper we consider the problem of computing an $\epsilon$-optimal policy of a discounted Markov Decision Process (DMDP) provided we can only access its transition function through a generative sampling model that given any state-action pair samples from the transition function in $O(1)$ time.

**13. [Near-Optimal Time and Sample Complexities for Solving Markov Decision Processes with a Generative Model](https://openalex.org/W2890347272)**

> Given such a DMDP with states $\states$, actions $\actions$, discount factor $\gamma\in(0,1)$, and rewards in range $[0, 1]$ we provide an algorithm which computes an $\epsilon$-optimal policy with probability $1 - \delta$ where {\it both} the run time spent and number of sample taken is upper bounded by \[ O\left[\frac{|\cS||\cA|}{(1-\gamma)^3 \epsilon^2} \log \left(\frac{|\cS||\cA|}{(1-\gamma)\delta \epsilon} \right) \log\left(\frac{1}{(1-\gamma)\epsilon}\right)\right] ~.
