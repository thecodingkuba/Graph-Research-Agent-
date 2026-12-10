# Which objectives and scale parameters change the communities recovered from a graph?

## Findings

“Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.” [W3040115141](https://openalex.org/W3040115141)

“Most existing methods degenerate the applicability of models due to their intractable hyper-parameters triggered by various regularization terms.” [W3044063956](https://openalex.org/W3044063956)

“Despite its simplicity, our model outperforms the existing baselines by a large margin in the task of community recovery.” [W2922080080](https://openalex.org/W2922080080)

“We establish through an extensive experimental evaluation that the proposed model is effective, scalable and robust to hyperparameter settings.” [W2922080080](https://openalex.org/W2922080080)

“They also usually optimize their objectives based on fixed graph similarity matrices of all views.” [W2921065608](https://openalex.org/W2921065608)

## Research directions

Compare Intervention with No Intervention, measuring Performance in community recovery. [W2979174981](https://openalex.org/W2979174981)

Compare Fixed Graph Similarity Matrices with Dynamic Graph Similarity Matrices, measuring Clustering accuracy. [W2921065608](https://openalex.org/W2921065608)

## Open questions

- How do different objectives and scale parameters affect the robustness of graph-based clustering methods?
- What is the impact of varying the graph similarity matrices on the performance of multi-view clustering methods?

## Source excerpts

**1. [Graph Clustering with Graph Neural Networks](https://openalex.org/W3040115141)**

> Surprisingly, the answer is no - current GNN pooling methods often fail to recover the cluster structure in cases where simple baselines, such as k-means applied on learned representations, work well.

**2. [Multiview Clustering: A Scalable and Parameter-Free Bipartite Graph Fusion Method](https://openalex.org/W3044063956)**

> Most existing methods degenerate the applicability of models due to their intractable hyper-parameters triggered by various regularization terms.

**3. [Multiview Clustering: A Scalable and Parameter-Free Bipartite Graph Fusion Method](https://openalex.org/W3044063956)**

> Our formulation coalesces multiple view-wise graphs straightforward and learns the weights as well as the joint graph interactively, which could actively release the model from any weight-related hyper-parameters.

**4. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> Despite its simplicity, our model outperforms the existing baselines by a large margin in the task of community recovery.

**5. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> We establish through an extensive experimental evaluation that the proposed model is effective, scalable and robust to hyperparameter settings.

**6. [Learning Neural Causal Models from Unknown Interventions](https://openalex.org/W2979174981)**

> Interventional data provides much richer information about the underlying data-generating process.

**7. [Learning Neural Causal Models from Unknown Interventions](https://openalex.org/W2979174981)**

> The proposed method is even applicable in the challenging and realistic case that the identity of the intervened upon variable is unknown.

**8. [GMC: Graph-Based Multi-View Clustering](https://openalex.org/W2921065608)**

> They also usually optimize their objectives based on fixed graph similarity matrices of all views.

**9. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> We show that our proposed model can also be viewed as a robust version of manifold regularized robust principle component analysis (RPCA), where the quality of the graph plays a critical role.

**10. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> The proposed model is able to boost the performance of data clustering, semisupervised classification, and data recovery significantly, primarily due to two key factors: 1) enhanced low-rank recovery by exploiting the graph smoothness assumption and 2) improved graph construction by exploiting clean data recovered by RPCA.
