# How do replay buffers decide which old experiences to retain under a fixed memory budget?

## Findings

“In prior work, experience transitions were uniformly sampled from a replay memory.” [W2201581102](https://openalex.org/W2201581102)

“We use prioritized experience replay in Deep Q-Networks (DQN), a reinforcement learning algorithm that achieved human-level performance across many Atari games.” [W2201581102](https://openalex.org/W2201581102)

## Research directions

Compare Prioritized Experience Replay with Uniform Sampling, measuring Improved performance in Deep Q-Networks (DQN) across Atari games. [W2201581102](https://openalex.org/W2201581102)

## Open questions

- How does the prioritization mechanism in replay buffers affect the diversity of experiences retained?
- What is the impact of varying the memory budget on the prioritization of experiences?

## Source excerpts

**1. [Prioritized Experience Replay](https://openalex.org/W2201581102)**

> In prior work, experience transitions were uniformly sampled from a replay memory.

**2. [Prioritized Experience Replay](https://openalex.org/W2201581102)**

> We use prioritized experience replay in Deep Q-Networks (DQN), a reinforcement learning algorithm that achieved human-level performance across many Atari games.
