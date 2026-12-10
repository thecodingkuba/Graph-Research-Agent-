# How can logged decisions estimate the value of an untried policy without deploying it?

## Findings

“Instead of de novo synthesis of data, here we assume logged, real experience and model alternative outcomes of this experience under counterfactual actions, actions that were not actually taken.” [W2900677074](https://openalex.org/W2900677074)

“It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.” [W2900677074](https://openalex.org/W2900677074)

## Research directions

Compare counterfactual evaluation with de novo synthesis of data, measuring alternative outcomes of logged experience under counterfactual actions. [W2900677074](https://openalex.org/W2900677074)

Compare hyperparameter selection with different hyperparameters, measuring best policy from a set of many policies trained using different hyperparameters. [W4287714048](https://openalex.org/W4287714048)

## Open questions

- How can we ensure that the counterfactual evaluation method provides reliable estimates of policy value?
- What are the limitations of hyperparameter selection methods when applied to offline reinforcement learning?

## Source excerpts

**1. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> Instead of de novo synthesis of data, here we assume logged, real experience and model alternative outcomes of this experience under counterfactual actions, actions that were not actually taken.

**2. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> It leverages structural causal models for counterfactual evaluation of arbitrary policies on individual off-policy episodes.

**3. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> methods for choosing the best policy from a set of many policies trained using different hyperparameters, given only logged data.

**4. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.

**5. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> Offline REM trained on the DQN replay dataset surpasses strong RL baselines.

**6. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> We demonstrate that recent off-policy deep RL algorithms, even when trained solely on this fixed dataset, outperform the fully trained DQN agent.

**7. [The Dependence of Effective Planning Horizon on Model Accuracy](https://openalex.org/W2115008305)**

> However, perhaps surprisingly, when the model available to the agent is estimated from data, as will be the case in most real-world problems, the policy found using a shorter planning horizon can actually be better than a policy learned with the true horizon.

**8. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> Demystifying the Curse of Horizon in Offline Reinforcement Learning in Order to Break It Offline reinforcement learning (RL), where we evaluate and learn new policies using existing off-policy data, is crucial in applications where experimentation is challenging and simulation unreliable, such as medicine.

**9. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> In “Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning,” Kallus and Uehara set out to understand these limits and when they can be broken.

**10. [Taming the Noise in Reinforcement Learning via Soft Updates](https://openalex.org/W2402108766)**

> Moreover, G-learning enables the natural incorporation of prior domain knowledge, when available.

**11. [Taming the Noise in Reinforcement Learning via Soft Updates](https://openalex.org/W2402108766)**

> The stochastic nature of G-learning also makes it avoid some exploration costs, a property usually attributed only to on-policy algorithms.

**12. [AI, Opacity, and Personal Autonomy](https://openalex.org/W4296638419)**

> Building on a causal account of transparency and opacity as well as recent work on the value of causal explanation, I formulate a moral concern for opaque algorithms that is yet to receive a systematic treatment in the literature: when such algorithms are used in life-changing decisions, they can obstruct us from effectively shaping our lives according to our goals and preferences, thus undermining our autonomy.
