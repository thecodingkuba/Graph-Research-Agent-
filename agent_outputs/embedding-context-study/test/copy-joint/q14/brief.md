# How can density-based clustering recover irregularly shaped groups in noisy data?

## Findings

“In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).” [W2996027253](https://openalex.org/W2996027253)

“It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.” [W4385757408](https://openalex.org/W4385757408)

## Research directions

Compare KNN-BLOCK DBSCAN with other current variants of DBSCAN, measuring high accuracy, outperforms other current variants of DBSCAN, including ρ-approximate DBSCAN and AnyDBC. [W2996027253](https://openalex.org/W2996027253)

Compare RNN-DBSCAN with DBSCAN, measuring preferable in two aspects. [W2779640815](https://openalex.org/W2779640815)

## Open questions

- What are the specific conditions under which KNN-BLOCK DBSCAN outperforms other DBSCAN variants?
- How does RNN-DBSCAN's use of reverse nearest neighbor density estimates improve its performance in noisy data environments?

## Source excerpts

**1. [Robust Multi-View Clustering With Noisy Correspondence](https://openalex.org/W4400524870)**

> This assumption is unrealistic in many real-world scenarios, where noise, occlusion, or sensor differences can inevitably cause misaligned data.

**2. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).

**3. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> The experimental results show that KNN-BLOCK DBSCAN is an effective approximate DBSCAN algorithm with high accuracy, and outperforms other current variants of DBSCAN, including ρ-approximate DBSCAN and AnyDBC.

**4. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> Clustering is performed using a DBSCAN-like approach based on k nearest neighbor graph traversals through dense observations.

**5. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**6. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.

**7. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> It has been introduced into supervised learning by Xia et al.

**8. [Probabilistic Random Forest: A Machine Learning Algorithm for Noisy Data Sets](https://openalex.org/W2900872689)**

> To do so, the Probabilistic Random Forest (PRF) algorithm treats the features and labels as probability distribution functions, rather than deterministic quantities.

**9. [Probabilistic Random Forest: A Machine Learning Algorithm for Noisy Data Sets](https://openalex.org/W2900872689)**

> We perform a variety of experiments where we inject different types of noise into a data set and compare the accuracy of the PRF to that of RF.

**10. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> However, real data are often corrupted, which may cause the learned graph to be inexact or unreliable.

**11. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> We show that our proposed model can also be viewed as a robust version of manifold regularized robust principle component analysis (RPCA), where the quality of the graph plays a critical role.

**12. [Molecular Insights from Conformational Ensembles via Machine Learning](https://openalex.org/W2994669396)**

> Machine learning (ML) provides powerful dimensionality reduction tools.

**13. [Molecular Insights from Conformational Ensembles via Machine Learning](https://openalex.org/W2994669396)**

> However, such methods are often criticized as resembling black boxes with limited human-interpretable insight.

**14. [TabTransformer: Tabular Data Modeling Using Contextual Embeddings](https://openalex.org/W3111356309)**

> Furthermore, we demonstrate that the contextual embeddings learned from TabTransformer are highly robust against both missing and noisy data features, and provide better interpretability.

**15. [Earthquake transformer—an attentive deep-learning model for simultaneous earthquake detection and phase picking](https://openalex.org/W3047855151)**

> We show that our model outperforms previous deep-learning and traditional phase-picking and detection algorithms.

**16. [Earthquake transformer—an attentive deep-learning model for simultaneous earthquake detection and phase picking](https://openalex.org/W3047855151)**

> Applying our model to 5 weeks of continuous data recorded during 2000 Tottori earthquakes in Japan, we were able to detect and locate two times more earthquakes using only a portion (less than 1/3) of seismic stations.
