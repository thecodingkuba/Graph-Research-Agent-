# Which objectives and scale parameters change the communities recovered from a graph?

## Findings

“As the models and the unknown parameters increase in size, the data-driven normalisation of the simulation approach can be the preferred option, because it does not aggravate non-identifiability and allows for obtaining parameter estimates in a reasonable amount of time.” [W2741052609](https://openalex.org/W2741052609)

“Here we show that the scaling factor approach increases, compared to data-driven normalisation of the simulations, the degree of practical non-identifiability, defined as the number of directions in the parameter space, along which parameters are not identifiable.” [W2741052609](https://openalex.org/W2741052609)

## Research directions

Compare scaling factor approach with data-driven normalisation of the simulations, measuring increased degree of practical non-identifiability. [W2741052609](https://openalex.org/W2741052609)

Compare Deep Modularity Networks (DMoN) with k-means applied on learned representations, measuring recovery of challenging clustering structure. [W3040115141](https://openalex.org/W3040115141)

## Open questions

- What specific parameters are practically unidentifiable in large-scale kinetic models of biosystems?
- How does the degree of practical non-identifiability change with the scaling factor approach compared to data-driven normalisation of the simulations?

## Source excerpts

**1. [Performance of objective functions and optimisation procedures for parameter estimation in system biology models](https://openalex.org/W2741052609)**

> As the models and the unknown parameters increase in size, the data-driven normalisation of the simulation approach can be the preferred option, because it does not aggravate non-identifiability and allows for obtaining parameter estimates in a reasonable amount of time.

**2. [Performance of objective functions and optimisation procedures for parameter estimation in system biology models](https://openalex.org/W2741052609)**

> Here we show that the scaling factor approach increases, compared to data-driven normalisation of the simulations, the degree of practical non-identifiability, defined as the number of directions in the parameter space, along which parameters are not identifiable.

**3. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.

**4. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> To address these methods' poor performance in clustering, we introduce Deep Modularity Networks (DMoN), an unsupervised pooling method inspired by the modularity measure of clustering quality, and show how it tackles recovery of the challenging clustering structure of real-world graphs.

**5. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> Despite its simplicity, our model outperforms the existing baselines by a large margin in the task of community recovery.

**6. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> We establish through an extensive experimental evaluation that the proposed model is effective, scalable and robust to hyperparameter settings.

**7. [Parameter identifiability analysis and visualization in large-scale kinetic models of biosystems](https://openalex.org/W2611216337)**

> Some of these parameters are often practically unidentifiable, that is, their values cannot be uniquely determined from the available data.

**8. [Parameter identifiability analysis and visualization in large-scale kinetic models of biosystems](https://openalex.org/W2611216337)**

> The results files can be visualized using Cytoscape, showing the identifiable and non-identifiable groups of parameters together with the model structure in the same graph.
