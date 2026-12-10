# Which objectives and scale parameters change the communities recovered from a graph?

## Findings

“Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.” [W3040115141](https://openalex.org/W3040115141)

“To address these methods' poor performance in clustering, we introduce Deep Modularity Networks (DMoN), an unsupervised pooling method inspired by the modularity measure of clustering quality, and show how it tackles recovery of the challenging clustering structure of real-world graphs.” [W3040115141](https://openalex.org/W3040115141)

“We establish through an extensive experimental evaluation that the proposed model is effective, scalable and robust to hyperparameter settings.” [W2922080080](https://openalex.org/W2922080080)

“We also perform an ablation study that confirms that GNN is the key ingredient to the power of the proposed model.” [W2922080080](https://openalex.org/W2922080080)

“Most existing methods degenerate the applicability of models due to their intractable hyper-parameters triggered by various regularization terms.” [W3044063956](https://openalex.org/W3044063956)

## Research directions

Compare Deep Modularity Networks (DMoN) with k-means, measuring recovery of cluster structure. [W3040115141](https://openalex.org/W3040115141)

Compare GNN with not specified, measuring power of the model. [W2922080080](https://openalex.org/W2922080080)

## Open questions

- What specific hyperparameters of DMoN affect the recovery of cluster structure?
- How do the weights learned by the proposed model in Multiview Clustering method influence the performance on different views?

## Source excerpts

**1. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.

**2. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> To address these methods' poor performance in clustering, we introduce Deep Modularity Networks (DMoN), an unsupervised pooling method inspired by the modularity measure of clustering quality, and show how it tackles recovery of the challenging clustering structure of real-world graphs.

**3. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> We establish through an extensive experimental evaluation that the proposed model is effective, scalable and robust to hyperparameter settings.

**4. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> We also perform an ablation study that confirms that GNN is the key ingredient to the power of the proposed model.

**5. [Multiview Clustering: A Scalable and Parameter-Free Bipartite Graph Fusion Method](https://openalex.org/W3044063956)**

> Most existing methods degenerate the applicability of models due to their intractable hyper-parameters triggered by various regularization terms.

**6. [Multiview Clustering: A Scalable and Parameter-Free Bipartite Graph Fusion Method](https://openalex.org/W3044063956)**

> Our formulation coalesces multiple view-wise graphs straightforward and learns the weights as well as the joint graph interactively, which could actively release the model from any weight-related hyper-parameters.
