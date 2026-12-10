# How do replay buffers decide which old experiences to retain under a fixed memory budget?

## Findings

Prioritized Experience Replay (W2201581102) uses uniformly sampled experience transitions from a replay memory. [W2201581102](https://openalex.org/W2201581102)

A large replay buffer can significantly hurt the performance (W2772721022). [W2772721022](https://openalex.org/W2772721022)

## Research directions

How does a replay buffer prioritize and retain old experiences under a fixed memory budget, and what factors influence this decision-making process? [W2201581102](https://openalex.org/W2201581102)

How do replay buffers prioritize and retain old experiences under a fixed memory budget, and what factors influence their decision-making process? [W2201581102](https://openalex.org/W2201581102) [W2772721022](https://openalex.org/W2772721022)

## Open questions

- The proposed O(1) method to remedy the negative influence of a large replay buffer (W2772721022) is not tested or validated.

## Source excerpts

**1. [Prioritized Experience Replay](https://openalex.org/W2201581102)**

> In prior work, experience transitions were uniformly sampled from a replay memory.

**2. [Prioritized Experience Replay](https://openalex.org/W2201581102)**

> We use prioritized experience replay in Deep Q-Networks (DQN), a reinforcement learning algorithm that achieved human-level performance across many Atari games.

**3. [A Deeper Look at Experience Replay](https://openalex.org/W2772721022)**

> We showcase that a large replay buffer can significantly hurt the performance.

**4. [A Deeper Look at Experience Replay](https://openalex.org/W2772721022)**

> Moreover, we propose a simple O(1) method to remedy the negative influence of a large replay buffer.
