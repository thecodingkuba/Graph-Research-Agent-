# How do community detection methods identify modules in a network at different scales?

## Findings

“We propose Graph2Gauss - an approach that can efficiently learn versatile node embeddings on large scale (attributed) graphs that show strong performance on tasks such as link prediction and node classification.” [W2771035597](https://openalex.org/W2771035597)

“The few existing approaches focus on detecting disjoint communities, even though communities in real graphs are well known to be overlapping.” [W2922080080](https://openalex.org/W2922080080)

## Research directions

Compare Graph2Gauss with k-means, measuring link prediction and node classification performance. [W2771035597](https://openalex.org/W2771035597)

Compare Graph Neural Networks with k-means, measuring recovery of cluster structure. [W2922080080](https://openalex.org/W2922080080)

## Open questions

- What is the performance of Graph2Gauss on link prediction and node classification compared to other methods?
- How does the performance of k-means on learned representations compare to Graph Neural Networks in recovering cluster structure?

## Source excerpts

**1. [Deep Gaussian Embedding of Graphs: Unsupervised Inductive Learning via Ranking](https://openalex.org/W2771035597)**

> We propose Graph2Gauss - an approach that can efficiently learn versatile node embeddings on large scale (attributed) graphs that show strong performance on tasks such as link prediction and node classification.

**2. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> The few existing approaches focus on detecting disjoint communities, even though communities in real graphs are well known to be overlapping.

**3. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.
