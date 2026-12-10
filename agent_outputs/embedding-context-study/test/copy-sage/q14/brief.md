# How can density-based clustering recover irregularly shaped groups in noisy data?

## Findings

“In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).” [W2996027253](https://openalex.org/W2996027253)

“It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.” [W4385757408](https://openalex.org/W4385757408)

“Clustering is performed using a DBSCAN-like approach based on k nearest neighbor graph traversals through dense observations.” [W2779640815](https://openalex.org/W2779640815)

“RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.” [W2779640815](https://openalex.org/W2779640815)

“Subspace learning is widely used in extracting discriminative features for classification.” [W2273827415](https://openalex.org/W2273827415)

## Research directions

Compare KNN-BLOCK DBSCAN with other current variants of DBSCAN, measuring high accuracy, outperforms other current variants of DBSCAN, including ρ-approximate DBSCAN and AnyDBC. [W2996027253](https://openalex.org/W2996027253) [W2779640815](https://openalex.org/W2779640815)

Compare RNN-DBSCAN with DBSCAN, measuring preferable to the popular density-based clustering algorithm DBSCAN in two aspects. [W2779640815](https://openalex.org/W2779640815)

## Open questions

- How does the density-based clustering approach by fast search and find of density peaks and density-based spatial clustering of applications with noise perform on irregularly shaped groups in noisy data?
- What are the limitations of subspace learning methods when data are contaminated with severe noise?

## Source excerpts

**1. [Robust Multi-View Clustering With Noisy Correspondence](https://openalex.org/W4400524870)**

> This assumption is unrealistic in many real-world scenarios, where noise, occlusion, or sensor differences can inevitably cause misaligned data.

**2. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).

**3. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> The experimental results show that KNN-BLOCK DBSCAN is an effective approximate DBSCAN algorithm with high accuracy, and outperforms other current variants of DBSCAN, including ρ-approximate DBSCAN and AnyDBC.

**4. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.

**5. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> It has been introduced into supervised learning by Xia et al.

**6. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> Clustering is performed using a DBSCAN-like approach based on k nearest neighbor graph traversals through dense observations.

**7. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**8. [Molecular Insights from Conformational Ensembles via Machine Learning](https://openalex.org/W2994669396)**

> Machine learning (ML) provides powerful dimensionality reduction tools.

**9. [Molecular Insights from Conformational Ensembles via Machine Learning](https://openalex.org/W2994669396)**

> We benchmark the performance of several methods, including neural networks, random forests, and principal component analysis, using a toy model with properties reminiscent of macromolecular behavior.

**10. [Gene regulatory network inference from sparsely sampled noisy data](https://openalex.org/W3100379134)**

> Benchmarked with both real and simulated time-series data covering many different gene regulatory networks, BINGO clearly and consistently outperforms state-of-the-art methods.

**11. [Gene regulatory network inference from sparsely sampled noisy data](https://openalex.org/W3100379134)**

> While time series data are nowadays widely available, they are typically noisy, with low sampling frequency and overall small number of samples.

**12. [PhaseNet 2.0: Phase Unwrapping of Noisy Data Based on Deep Learning Approach](https://openalex.org/W3010584812)**

> The proposed method, unlike our previous approach PhaseNet, does not require post-processing, highly robust to noise, accurately unwraps the phase even at the severe noise level of -5 dB, and can unwrap the phase maps even at relatively high dynamic ranges.

**13. [Robust Sparse Linear Discriminant Analysis](https://openalex.org/W2791052411)**

> Moreover, the proposed method is robust to the noisy data.

**14. [TabTransformer: Tabular Data Modeling Using Contextual Embeddings](https://openalex.org/W3111356309)**

> Furthermore, we demonstrate that the contextual embeddings learned from TabTransformer are highly robust against both missing and noisy data features, and provide better interpretability.

**15. [Will Affective Computing Emerge From Foundation Models and General Artificial Intelligence? A First Evaluation of ChatGPT](https://openalex.org/W4367353919)**

> ChatGPT further shows robustness against noisy data, where the Word2Vec model achieves worse results due to noise.

**16. [Will Affective Computing Emerge From Foundation Models and General Artificial Intelligence? A First Evaluation of ChatGPT](https://openalex.org/W4367353919)**

> On the other hand, ChatGPT provides decent results and is relatively comparable to the Word2Vec and BoW baselines.

**17. [Learning Robust and Discriminative Subspace With Low-Rank Constraints](https://openalex.org/W2273827415)**

> Subspace learning is widely used in extracting discriminative features for classification.

**18. [Learning Robust and Discriminative Subspace With Low-Rank Constraints](https://openalex.org/W2273827415)**

> However, when data are contaminated with severe noise, the performance of most existing subspace learning methods would be limited.

**19. [A Fast Density and Grid Based Clustering Method for Data With Arbitrary Shapes and Noise](https://openalex.org/W2549636757)**

> Clustering approach by fast search and find of density peaks and density-based spatial clustering of applications with noise, and so many other methods are reported to be capable of completing this task but are limited by their computation time of mutual distances between points or patterns.
