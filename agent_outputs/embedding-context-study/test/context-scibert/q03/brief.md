# Which objectives and scale parameters change the communities recovered from a graph?

## Findings

“Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.” [W3040115141](https://openalex.org/W3040115141)

“They also usually optimize their objectives based on fixed graph similarity matrices of all views.” [W2921065608](https://openalex.org/W2921065608)

“We establish through an extensive experimental evaluation that the proposed model is effective, scalable and robust to hyperparameter settings.” [W2922080080](https://openalex.org/W2922080080)

“Here we show that the scaling factor approach increases, compared to data-driven normalisation of the simulations, the degree of practical non-identifiability, defined as the number of directions in the parameter space, along which parameters are not identifiable.” [W2741052609](https://openalex.org/W2741052609)

“Further, the results indicate that data-driven normalisation of the simulations greatly improve the speed of convergence of all tested algorithms when the overall number of unknown parameters is relatively large (74 parameters in our test problems).” [W2741052609](https://openalex.org/W2741052609)

## Research directions

Compare anchor selecting and subsequent subspace graph construction with traditional algorithms, measuring clustering performance. [W4200226646](https://openalex.org/W4200226646)

Compare fixed graph similarity matrices with learned representations, measuring cluster structure recovery. [W3040115141](https://openalex.org/W3040115141) [W2921065608](https://openalex.org/W2921065608)

## Open questions

- What is the impact of varying the scaling factor on the identifiability of system biology models?
- How does the choice of hyper-parameters in graph-based clustering methods affect the robustness of the recovered communities?

## Source excerpts

**1. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.

**2. [Multiview Clustering: A Scalable and Parameter-Free Bipartite Graph Fusion Method](https://openalex.org/W3044063956)**

> Most existing methods degenerate the applicability of models due to their intractable hyper-parameters triggered by various regularization terms.

**3. [Multiview Clustering: A Scalable and Parameter-Free Bipartite Graph Fusion Method](https://openalex.org/W3044063956)**

> Our formulation coalesces multiple view-wise graphs straightforward and learns the weights as well as the joint graph interactively, which could actively release the model from any weight-related hyper-parameters.

**4. [GMC: Graph-Based Multi-View Clustering](https://openalex.org/W2921065608)**

> They also usually optimize their objectives based on fixed graph similarity matrices of all views.

**5. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> Despite its simplicity, our model outperforms the existing baselines by a large margin in the task of community recovery.

**6. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> We establish through an extensive experimental evaluation that the proposed model is effective, scalable and robust to hyperparameter settings.

**7. [Performance of objective functions and optimisation procedures for parameter estimation in system biology models](https://openalex.org/W2741052609)**

> Here we show that the scaling factor approach increases, compared to data-driven normalisation of the simulations, the degree of practical non-identifiability, defined as the number of directions in the parameter space, along which parameters are not identifiable.

**8. [Performance of objective functions and optimisation procedures for parameter estimation in system biology models](https://openalex.org/W2741052609)**

> Further, the results indicate that data-driven normalisation of the simulations greatly improve the speed of convergence of all tested algorithms when the overall number of unknown parameters is relatively large (74 parameters in our test problems).

**9. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> We show that our proposed model can also be viewed as a robust version of manifold regularized robust principle component analysis (RPCA), where the quality of the graph plays a critical role.

**10. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> The proposed model is able to boost the performance of data clustering, semisupervised classification, and data recovery significantly, primarily due to two key factors: 1) enhanced low-rank recovery by exploiting the graph smoothness assumption and 2) improved graph construction by exploiting clean data recovered by RPCA.

**11. [Learning Neural Causal Models from Unknown Interventions](https://openalex.org/W2979174981)**

> However, there are theoretical limitations on the identifiability of underlying structures obtained from observational data alone.

**12. [Fast Parameter-Free Multi-View Subspace Clustering With Consensus Anchor Guidance](https://openalex.org/W4200226646)**

> As a result, the procedures of anchor selecting and subsequent subspace graph construction are separated from each other which may adversely affect clustering performance.

**13. [Fast Parameter-Free Multi-View Subspace Clustering With Consensus Anchor Guidance](https://openalex.org/W4200226646)**

> Moreover, the involved hyper-parameters further limit the application of traditional algorithms.
