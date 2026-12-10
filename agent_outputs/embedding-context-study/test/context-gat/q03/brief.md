# Which objectives and scale parameters change the communities recovered from a graph?

## Findings

“As the models and the unknown parameters increase in size, the data-driven normalisation of the simulation approach can be the preferred option, because it does not aggravate non-identifiability and allows for obtaining parameter estimates in a reasonable amount of time.” [W2741052609](https://openalex.org/W2741052609)

“Here we show that the scaling factor approach increases, compared to data-driven normalisation of the simulations, the degree of practical non-identifiability, defined as the number of directions in the parameter space, along which parameters are not identifiable.” [W2741052609](https://openalex.org/W2741052609)

## Research directions

Compare scaling factor approach with data-driven normalisation of the simulations, measuring increased degree of practical non-identifiability. [W2741052609](https://openalex.org/W2741052609)

Compare Deep Modularity Networks (DMoN) with simple baselines, measuring recovery of challenging clustering structure. [W3040115141](https://openalex.org/W3040115141)

## Open questions

- What specific hyper-parameters in the scaling factor approach affect the degree of practical non-identifiability?
- How does the choice of the graph construction method in Multiview Clustering influence the performance of the model?

## Source excerpts

**1. [Performance of objective functions and optimisation procedures for parameter estimation in system biology models](https://openalex.org/W2741052609)**

> As the models and the unknown parameters increase in size, the data-driven normalisation of the simulation approach can be the preferred option, because it does not aggravate non-identifiability and allows for obtaining parameter estimates in a reasonable amount of time.

**2. [Performance of objective functions and optimisation procedures for parameter estimation in system biology models](https://openalex.org/W2741052609)**

> Here we show that the scaling factor approach increases, compared to data-driven normalisation of the simulations, the degree of practical non-identifiability, defined as the number of directions in the parameter space, along which parameters are not identifiable.

**3. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.

**4. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> To address these methods' poor performance in clustering, we introduce Deep Modularity Networks (DMoN), an unsupervised pooling method inspired by the modularity measure of clustering quality, and show how it tackles recovery of the challenging clustering structure of real-world graphs.

**5. [Multiview Clustering: A Scalable and Parameter-Free Bipartite Graph Fusion Method](https://openalex.org/W3044063956)**

> Most existing methods degenerate the applicability of models due to their intractable hyper-parameters triggered by various regularization terms.

**6. [Multiview Clustering: A Scalable and Parameter-Free Bipartite Graph Fusion Method](https://openalex.org/W3044063956)**

> Our formulation coalesces multiple view-wise graphs straightforward and learns the weights as well as the joint graph interactively, which could actively release the model from any weight-related hyper-parameters.

**7. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> We show that our proposed model can also be viewed as a robust version of manifold regularized robust principle component analysis (RPCA), where the quality of the graph plays a critical role.

**8. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> The proposed model is able to boost the performance of data clustering, semisupervised classification, and data recovery significantly, primarily due to two key factors: 1) enhanced low-rank recovery by exploiting the graph smoothness assumption and 2) improved graph construction by exploiting clean data recovered by RPCA.

**9. [Learning Neural Causal Models from Unknown Interventions](https://openalex.org/W2979174981)**

> However, there are theoretical limitations on the identifiability of underlying structures obtained from observational data alone.

**10. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> We establish through an extensive experimental evaluation that the proposed model is effective, scalable and robust to hyperparameter settings.

**11. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> We also perform an ablation study that confirms that GNN is the key ingredient to the power of the proposed model.
