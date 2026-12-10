# Which objectives and scale parameters change the communities recovered from a graph?

## Findings

“Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.” [W3040115141](https://openalex.org/W3040115141)

“Despite its simplicity, our model outperforms the existing baselines by a large margin in the task of community recovery.” [W2922080080](https://openalex.org/W2922080080)

## Research directions

Compare Deep Modularity Networks (DMoN) with k-means, measuring recovery of challenging clustering structure of real-world graphs. [W3040115141](https://openalex.org/W3040115141)

Compare Graph Neural Networks with k-means, measuring community recovery. [W3043558371](https://openalex.org/W3043558371) [W2922080080](https://openalex.org/W2922080080)

## Open questions

- How do scaling factors and data-driven normalisation affect the performance of parameter estimation in system biology models?
- What is the impact of the global scaling parameter on the alignment of topological structures across datasets in single-cell multi-omics integration?

## Source excerpts

**1. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.

**2. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> To address these methods' poor performance in clustering, we introduce Deep Modularity Networks (DMoN), an unsupervised pooling method inspired by the modularity measure of clustering quality, and show how it tackles recovery of the challenging clustering structure of real-world graphs.

**3. [Performance of objective functions and optimisation procedures for parameter estimation in system biology models](https://openalex.org/W2741052609)**

> The scaling factor approach, which is commonly used for parameter estimation in dynamic systems, introduces scaling factors that multiply the simulations to convert them to the scale of the data.

**4. [Performance of objective functions and optimisation procedures for parameter estimation in system biology models](https://openalex.org/W2741052609)**

> The data-driven normalisation of the simulation approach implies that simulations are normalised in the same way as the data, making both directly comparable.

**5. [Unsupervised topological alignment for single-cell multi-omics integration](https://openalex.org/W3043558371)**

> To match the complex non-linear geometrical distorted low-dimensional structures across datasets, UnionCom proposes and adjusts a global scaling parameter on distance matrices for aligning similar topological structures.

**6. [Unsupervised topological alignment for single-cell multi-omics integration](https://openalex.org/W3043558371)**

> SUPPLEMENTARY INFORMATION: Supplementary data are available at Bioinformatics online.

**7. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> Despite its simplicity, our model outperforms the existing baselines by a large margin in the task of community recovery.

**8. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> We establish through an extensive experimental evaluation that the proposed model is effective, scalable and robust to hyperparameter settings.

**9. [Parameter identifiability analysis and visualization in large-scale kinetic models of biosystems](https://openalex.org/W2611216337)**

> Some of these parameters are often practically unidentifiable, that is, their values cannot be uniquely determined from the available data.

**10. [Parameter identifiability analysis and visualization in large-scale kinetic models of biosystems](https://openalex.org/W2611216337)**

> The results files can be visualized using Cytoscape, showing the identifiable and non-identifiable groups of parameters together with the model structure in the same graph.

**11. [Multiview Clustering: A Scalable and Parameter-Free Bipartite Graph Fusion Method](https://openalex.org/W3044063956)**

> Most existing methods degenerate the applicability of models due to their intractable hyper-parameters triggered by various regularization terms.

**12. [Multiview Clustering: A Scalable and Parameter-Free Bipartite Graph Fusion Method](https://openalex.org/W3044063956)**

> Our formulation coalesces multiple view-wise graphs straightforward and learns the weights as well as the joint graph interactively, which could actively release the model from any weight-related hyper-parameters.
