# Which objectives and scale parameters change the communities recovered from a graph?

## Findings

“Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.” [W3040115141](https://openalex.org/W3040115141)

“To address these methods' poor performance in clustering, we introduce Deep Modularity Networks (DMoN), an unsupervised pooling method inspired by the modularity measure of clustering quality, and show how it tackles recovery of the challenging clustering structure of real-world graphs.” [W3040115141](https://openalex.org/W3040115141)

## Research directions

Compare Introduce Deep Modularity Networks (DMoN) with Simple baselines (e.g., k-means), measuring Recovery of cluster structure in real-world graphs. [W3040115141](https://openalex.org/W3040115141)

## Open questions

- How do different objectives and scale parameters affect the performance of DMoN?
- What is the impact of varying the modularity measure on the clustering quality of real-world graphs?

## Source excerpts

**1. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.

**2. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> To address these methods' poor performance in clustering, we introduce Deep Modularity Networks (DMoN), an unsupervised pooling method inspired by the modularity measure of clustering quality, and show how it tackles recovery of the challenging clustering structure of real-world graphs.
