# How do replay buffers decide which old experiences to retain under a fixed memory budget?

## Research directions

How do replay buffers prioritize experiences based on a fixed memory budget, and what is the mechanism by which recent experiences are retained over older ones? [W2772721022](https://openalex.org/W2772721022)

## Open questions

- The evidence provided does not specify how replay buffers decide which old experiences to retain under a fixed memory budget, only that a large replay buffer can negatively impact performance and a method to mitigate this is proposed.

## Source excerpts

**1. [A Deeper Look at Experience Replay](https://openalex.org/W2772721022)**

> We showcase that a large replay buffer can significantly hurt the performance.

**2. [A Deeper Look at Experience Replay](https://openalex.org/W2772721022)**

> Moreover, we propose a simple O(1) method to remedy the negative influence of a large replay buffer.
