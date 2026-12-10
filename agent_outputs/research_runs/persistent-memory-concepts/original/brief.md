# Discover novel approaches to improving persistent memory in LLM agents. Focus on learning which information to retain or forget based on downstream usefulness. Explore reinforcement learning, cognitive science, and database systems. Prioritize methods that do not require retraining the base LLM.

## Findings

Reinforcement Learning from Human Feedback (RLHF) is a variant of reinforcement learning (RL) that learns from human feedback instead of relying on an engineered reward function. [W4390215524](https://openalex.org/W4390215524)

Given an initial LLM policy, ReST produces a dataset by generating samples from the policy, which are then used to improve the LLM policy using offline RL algorithms. [W4386080611](https://openalex.org/W4386080611)

## Research directions

How can direct Nash optimization be applied to teach LLMs to selectively retain or forget information based on downstream usefulness, without requiring retraining, and what are the implications for persistent memory in LLM agents? [W4394591101](https://openalex.org/W4394591101)

Investigate whether offline training of a reinforcement learning dataset for an LLM can enhance persistent memory efficiency compared to online reinforcement learning fine-tuning methods, without requiring retraining the base model? [W4386080611](https://openalex.org/W4386080611)

Investigate how sparse and dense rewards, provided either heuristically or through a learned model, influence the persistent memory retention strategies of large language models (LLMs). Examine the impact on their ability to selectively retain or forget information based on downstream usefulness, without necessitatinga? [W4392617563](https://openalex.org/W4392617563)

## Open questions

- Prior alignment techniques like RLHF rely on high-quality human feedback data, which is expensive to create and often remains proprietary. (Ref: 3)

## Source excerpts

**1. [Survey on Large Language Model-Enhanced Reinforcement Learning: Concept, Taxonomy, and Methods](https://openalex.org/W4393763811)**

> With extensive pretrained knowledge and high-level general capabilities, large language models (LLMs) emerge as a promising avenue to augment reinforcement learning (RL) in aspects, such as multitask learning, sample efficiency, and high-level task planning.

**2. [Survey on Large Language Model-Enhanced Reinforcement Learning: Concept, Taxonomy, and Methods](https://openalex.org/W4393763811)**

> Utilizing the classical agent-environment interaction paradigm, we propose a structured taxonomy to systematically categorize LLMs' functionalities in RL, including four roles: information processor, reward designer, decision-maker, and generator.

**3. [OpenAssistant Conversations -- Democratizing Large Language Model Alignment](https://openalex.org/W4366341216)**

> However, state-of-the-art alignment techniques like RLHF rely on high-quality human feedback data, which is expensive to create and often remains proprietary.

**4. [Direct Nash Optimization: Teaching Language Models to Self-Improve with General Preferences](https://openalex.org/W4394591101)**

> The typical approach for post-training LLMs involves Reinforcement Learning from Human Feedback (RLHF), which traditionally separates reward learning and subsequent policy optimization.

**5. [Reinforced Self-Training (ReST) for Language Modeling](https://openalex.org/W4386080611)**

> Given an initial LLM policy, ReST produces a dataset by generating samples from the policy, which are then used to improve the LLM policy using offline RL algorithms.

**6. [Reinforced Self-Training (ReST) for Language Modeling](https://openalex.org/W4386080611)**

> ReST is more efficient than typical online RLHF methods because the training dataset is produced offline, which allows data reuse.

**7. [Teaching Large Language Models to Reason with Reinforcement Learning](https://openalex.org/W4392617563)**

> We investigate both sparse and dense rewards provided to the LLM both heuristically and via a learned reward model.

**8. [A Survey of Reinforcement Learning from Human Feedback](https://openalex.org/W4390215524)**

> Reinforcement learning from human feedback (RLHF) is a variant of reinforcement learning (RL) that learns from human feedback instead of relying on an engineered reward function.

**9. [A Survey of Reinforcement Learning from Human Feedback](https://openalex.org/W4390215524)**

> Building on prior work on the related setting of preference-based reinforcement learning (PbRL), it stands at the intersection of artificial intelligence and human-computer interaction.
