# How do replay buffers decide which old experiences to retain under a fixed memory budget?

## Findings

A large replay buffer can significantly hurt the performance. [W2772721022](https://openalex.org/W2772721022)

## Research directions

How does a replay buffer prioritize the retention of old experiences when operating under a fixed memory budget? [W2772721022](https://openalex.org/W2772721022)

How does a prioritized replay mechanism influence the retention of old experiences in a replay buffer under a fixed memory budget, and what are the underlying dynamics of experience prioritization? [W2741122588](https://openalex.org/W2741122588)

## Open questions

- The evidence does not provide specific details on how replay buffers decide which old experiences to retain under a fixed memory budget, only that a large replay buffer can negatively impact performance.
- The evidence does not describe a method to retain old experiences under a fixed memory budget, only a proposed O(1) method to remedy the negative influence of a large replay buffer.

## Source excerpts

**1. [A Deeper Look at Experience Replay](https://openalex.org/W2772721022)**

> We showcase that a large replay buffer can significantly hurt the performance.

**2. [A Deeper Look at Experience Replay](https://openalex.org/W2772721022)**

> Moreover, we propose a simple O(1) method to remedy the negative influence of a large replay buffer.

**3. [Leveraging Demonstrations for Deep Reinforcement Learning on Robotics Problems with Sparse Rewards](https://openalex.org/W2741122588)**

> Both demonstrations and actual interactions are used to fill a replay buffer and the sampling ratio between demonstrations and transitions is automatically tuned via a prioritized replay mechanism.
