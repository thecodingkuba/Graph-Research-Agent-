# How can logged decisions estimate the value of an untried policy without deploying it?

## Findings

“We demonstrate that the model-based (or “plug-in”) approach achieves minimax-optimal sample complexity without any burn-in cost for tabular Markov decision processes (MDPs).” [W4392591475](https://openalex.org/W4392591475)

“We prove that model-based offline RL yields ε-accuracy with a sample complexity of SCclipped⋆ (1−γ)3ε2(infinite-horizon MDPs),H4SCclipped⋆ ε2(finite-horizon MDPs), up to log factor, which is minimax optimal for the entire ε-range.” [W4392591475](https://openalex.org/W4392591475)

## Research directions

Compare model-based offline RL with model-based offline RL with different hyperparameters, measuring reaching ε-accuracy with a sample complexity of SCclipped⋆ (1−γ)3ε2(infinite-horizon MDPs),H4SCclipped⋆ ε2(finite-horizon MDPs), up to log-f. [W4287714048](https://openalex.org/W4287714048)

Compare offline RL algorithms with carefully controlled offline RL algorithms and methods for estimating Q values, measuring reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set. [W3009584650](https://openalex.org/W3009584650)

## Open questions

- How can we further optimize the model-based offline RL approach to achieve even better sample complexity?
- What are the best practices for choosing hyperparameters in offline RL algorithms?

## Source excerpts

**1. [Settling the sample complexity of model-based offline reinforcement learning](https://openalex.org/W4392591475)**

> We demonstrate that the model-based (or “plug-in”) approach achieves minimax-optimal sample complexity without any burn-in cost for tabular Markov decision processes (MDPs).

**2. [Settling the sample complexity of model-based offline reinforcement learning](https://openalex.org/W4392591475)**

> We prove that model-based offline RL yields ε-accuracy with a sample complexity of SCclipped⋆ (1−γ)3ε2(infinite-horizon MDPs),H4SCclipped⋆ ε2(finite-horizon MDPs), up to log factor, which is minimax optimal for the entire ε-range.

**3. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> methods for choosing the best policy from a set of many policies trained using different hyperparameters, given only logged data.

**4. [Hyperparameter Selection for Offline Reinforcement Learning](https://openalex.org/W4287714048)**

> Through large-scale empirical evaluation we show that: 1) offline RL algorithms are not robust to hyperparameter choices, 2) factors such as the offline RL algorithm and method for estimating Q values can have a big impact on hyperparameter selection, and 3) when we control those factors carefully, we can reliably rank policies across hyperparameter choices, and therefore choose policies which are close to the best policy in the set.

**5. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> Offline REM trained on the DQN replay dataset surpasses strong RL baselines.

**6. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> The DQN replay dataset can serve as an offline RL benchmark and is open-sourced.

**7. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> Demystifying the Curse of Horizon in Offline Reinforcement Learning in Order to Break It Offline reinforcement learning (RL), where we evaluate and learn new policies using existing off-policy data, is crucial in applications where experimentation is challenging and simulation unreliable, such as medicine.

**8. [Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning](https://openalex.org/W2994709386)**

> In “Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning,” Kallus and Uehara set out to understand these limits and when they can be broken.

**9. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> Learning policies on data synthesized by models can in principle quench the thirst of reinforcement learning algorithms for large amounts of real experience, which is often costly to acquire.

**10. [Woulda, Coulda, Shoulda: Counterfactually-Guided Policy Search](https://openalex.org/W2900677074)**

> Instead of de novo synthesis of data, here we assume logged, real experience and model alternative outcomes of this experience under counterfactual actions, actions that were not actually taken.

**11. [Empirical Study of Off-Policy Policy Evaluation for Reinforcement Learning](https://openalex.org/W3184459032)**

> Our work takes a strong focus on diversity of experimental design to enable stress testing of OPE methods.

**12. [Empirical Study of Off-Policy Policy Evaluation for Reinforcement Learning](https://openalex.org/W3184459032)**

> We provide a comprehensive benchmarking suite to study the interplay of different attributes on method performance.

**13. [DESPOT: Online POMDP Planning with Regularization](https://openalex.org/W2952258289)**

> A DESPOT focuses online planning on a set of randomly sampled scenarios and compactly captures the "execution" of all policies under these scenarios.

**14. [DESPOT: Online POMDP Planning with Regularization](https://openalex.org/W2952258289)**

> Regularization balances the estimated value of a policy under the sampled scenarios and the policy size, thus avoiding overfitting.
