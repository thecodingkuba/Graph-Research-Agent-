# How can density-based clustering recover irregularly shaped groups in noisy data?

## Findings

“In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).” [W2996027253](https://openalex.org/W2996027253)

“It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.” [W4385757408](https://openalex.org/W4385757408)

“Clustering is performed using a DBSCAN-like approach based on k nearest neighbor graph traversals through dense observations.” [W2779640815](https://openalex.org/W2779640815)

“RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.” [W2779640815](https://openalex.org/W2779640815)

## Research directions

Compare KNN-BLOCK DBSCAN with other current variants of DBSCAN, measuring high accuracy, outperforms other current variants of DBSCAN, including ρ-approximate DBSCAN and AnyDBC. [W2996027253](https://openalex.org/W2996027253) [W2779640815](https://openalex.org/W2779640815)

Compare RNN-DBSCAN with DBSCAN, measuring preferable to the popular density-based clustering algorithm DBSCAN in two aspects. [W2779640815](https://openalex.org/W2779640815)

## Open questions

- What are the specific conditions under which KNN-BLOCK DBSCAN outperforms other DBSCAN variants?
- How does RNN-DBSCAN's use of reverse nearest neighbor density estimates improve its performance compared to traditional DBSCAN?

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

**8. [Ensemble Machine Learning Approach for Quantitative Structure Activity Relationship Based Drug Discovery: A Review](https://openalex.org/W4387504727)**

> It emphasizes the significance of accurate QSAR models in streamlining candidate compound selection and highlights how ensemble methods, including AdaBoost, Gradient Boosting, Random Forest, Extra Trees, XGBoost, LightGBM, and CatBoost, effectively address challenges such as overfitting and noisy data.

**9. [Learning Robust and Discriminative Subspace With Low-Rank Constraints](https://openalex.org/W2273827415)**

> Subspace learning is widely used in extracting discriminative features for classification.

**10. [Learning Robust and Discriminative Subspace With Low-Rank Constraints](https://openalex.org/W2273827415)**

> However, when data are contaminated with severe noise, the performance of most existing subspace learning methods would be limited.

**11. [Molecular Insights from Conformational Ensembles via Machine Learning](https://openalex.org/W2994669396)**

> Machine learning (ML) provides powerful dimensionality reduction tools.

**12. [Molecular Insights from Conformational Ensembles via Machine Learning](https://openalex.org/W2994669396)**

> We benchmark the performance of several methods, including neural networks, random forests, and principal component analysis, using a toy model with properties reminiscent of macromolecular behavior.

**13. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> In this paper, we propose a novel robust graph learning scheme to learn reliable graphs from the real-world noisy data by adaptively removing noise and errors in the raw data.

**14. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> Learning graphs from data automatically have shown encouraging performance on clustering and semisupervised learning tasks.

**15. [k-fingerprinting: a Robust Scalable Website Fingerprinting Technique](https://openalex.org/W2269460187)**

> Our technique, k-fingerprinting, performs better than current state-of-the-art attacks even against website fingerprinting defenses, and we show that it is possible to launch a website fingerprinting attack in the face of a large amount of noisy data.

**16. [Earthquake transformer—an attentive deep-learning model for simultaneous earthquake detection and phase picking](https://openalex.org/W3047855151)**

> Performing these two related tasks in tandem improves model performance in each individual task by combining information in phases and in the full waveform of earthquake signals by using a hierarchical attention mechanism.
