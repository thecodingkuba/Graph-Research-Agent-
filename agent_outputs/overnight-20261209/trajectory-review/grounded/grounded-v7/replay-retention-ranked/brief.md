# How do replay buffers decide which old experiences to retain under a fixed memory budget?

## Findings

“In prior work, experience transitions were uniformly sampled from a replay memory.” [W2201581102](https://openalex.org/W2201581102)

“Moreover, we propose a simple O(1) method to remedy the negative influence of a large replay buffer.” [W2772721022](https://openalex.org/W2772721022)

## Research directions

Compare Prioritized Experience Replay with Uniform Sampling, measuring Performance Improvement. [W2201581102](https://openalex.org/W2201581102)

Compare Simple O(1) Method with Large Replay Buffer, measuring Negative Influence Reduction. [W2772721022](https://openalex.org/W2772721022)

## Open questions

- How does prioritization in replay buffers affect the selection of old experiences?
- What is the computational complexity of the proposed O(1) method for managing replay buffers?

## Source excerpts

**1. [Prioritized Experience Replay](https://openalex.org/W2201581102)**

> In prior work, experience transitions were uniformly sampled from a replay memory.

**2. [Prioritized Experience Replay](https://openalex.org/W2201581102)**

> We use prioritized experience replay in Deep Q-Networks (DQN), a reinforcement learning algorithm that achieved human-level performance across many Atari games.

**3. [A Deeper Look at Experience Replay](https://openalex.org/W2772721022)**

> We showcase that a large replay buffer can significantly hurt the performance.

**4. [A Deeper Look at Experience Replay](https://openalex.org/W2772721022)**

> Moreover, we propose a simple O(1) method to remedy the negative influence of a large replay buffer.
