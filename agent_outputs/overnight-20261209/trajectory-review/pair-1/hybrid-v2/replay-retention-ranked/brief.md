# How do replay buffers decide which old experiences to retain under a fixed memory budget?

## Findings

The proposed deep curriculum reinforcement learning (DCRL) takes the most advantage of experience replay by adaptively selecting appropriate transitions from replay memory based on the complexity of each transition. [W2793798239](https://openalex.org/W2793798239)

## Research directions

The criteria of complexity in DCRL consist of self-paced priority as well as coverage penalty. [W2793798239](https://openalex.org/W2793798239)

## Open questions

- The evidence provided focuses on DCRL and does not specifically address how replay buffers decide which old experiences to retain under a fixed memory budget for other reinforcement learning methods.

## Source excerpts

**1. [Self-Paced Prioritized Curriculum Learning With Coverage Penalty in Deep Reinforcement Learning](https://openalex.org/W2793798239)**

> The proposed deep curriculum reinforcement learning (DCRL) takes the most advantage of experience replay by adaptively selecting appropriate transitions from replay memory based on the complexity of each transition.

**2. [Self-Paced Prioritized Curriculum Learning With Coverage Penalty in Deep Reinforcement Learning](https://openalex.org/W2793798239)**

> The criteria of complexity in DCRL consist of self-paced priority as well as coverage penalty.

**3. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> The DQN replay dataset can serve as an offline RL benchmark and is open-sourced.

**4. [An Optimistic Perspective on Offline Reinforcement Learning](https://openalex.org/W3009584650)**

> Offline REM trained on the DQN replay dataset surpasses strong RL baselines.
