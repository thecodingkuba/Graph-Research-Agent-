# Which objectives and scale parameters change the communities recovered from a graph?

## Findings

“Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.” [W3040115141](https://openalex.org/W3040115141)

“To address these methods' poor performance in clustering, we introduce Deep Modularity Networks (DMoN), an unsupervised pooling method inspired by the modularity measure of clustering quality, and show how it tackles recovery of the challenging clustering structure of real-world graphs.” [W3040115141](https://openalex.org/W3040115141)

## Research directions

Compare Deep Modularity Networks (DMoN) with k-means applied on learned representations, measuring recovery of cluster structure in real-world graphs. [W3040115141](https://openalex.org/W3040115141)

Compare GNN with other pooling methods, measuring power of the proposed model. [W3040115141](https://openalex.org/W3040115141) [W2922080080](https://openalex.org/W2922080080)

## Open questions

- What specific scale parameters affect the performance of DMoN in graph clustering?
- How do different objectives in the training of GNNs influence the overlapping community detection performance?

## Source excerpts

**1. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.

**2. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> To address these methods' poor performance in clustering, we introduce Deep Modularity Networks (DMoN), an unsupervised pooling method inspired by the modularity measure of clustering quality, and show how it tackles recovery of the challenging clustering structure of real-world graphs.

**3. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> We establish through an extensive experimental evaluation that the proposed model is effective, scalable and robust to hyperparameter settings.

**4. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> We also perform an ablation study that confirms that GNN is the key ingredient to the power of the proposed model.
