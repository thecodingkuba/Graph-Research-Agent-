# How can density-based clustering recover irregularly shaped groups in noisy data?

## Findings

“In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).” [W2996027253](https://openalex.org/W2996027253)

“It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.” [W4385757408](https://openalex.org/W4385757408)

“It has been introduced into supervised learning by Xia et al.” [W4385757408](https://openalex.org/W4385757408)

## Research directions

Compare Granular-Ball-Based Density Peaks Clustering Algorithm with DBSCAN, measuring clustering accuracy and efficiency. [W4385757408](https://openalex.org/W4385757408)

Compare RNN-DBSCAN with ρ-approximate DBSCAN and AnyDBC, measuring clustering accuracy and efficiency. [W2779640815](https://openalex.org/W2779640815)

## Open questions

- What is the impact of noise level on the performance of Granular-Ball-Based Density Peaks Clustering Algorithm?
- How does the Granular-Ball-Based Density Peaks Clustering Algorithm compare to RNN-DBSCAN in handling noisy data?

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

**8. [Affective Image Content Analysis: Two Decades Review and New Perspectives](https://openalex.org/W3174134652)**

> We then summarize and compare the representative approaches on (1) emotion feature extraction, including both handcrafted and deep features, (2) learning methods on dominant emotion recognition, personalized emotion prediction, emotion distribution learning, and learning from noisy data or few labels, and (3) AICA based applications.

**9. [Molecular Insights from Conformational Ensembles via Machine Learning](https://openalex.org/W2994669396)**

> Machine learning (ML) provides powerful dimensionality reduction tools.

**10. [Molecular Insights from Conformational Ensembles via Machine Learning](https://openalex.org/W2994669396)**

> We benchmark the performance of several methods, including neural networks, random forests, and principal component analysis, using a toy model with properties reminiscent of macromolecular behavior.

**11. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> In this paper, we propose a novel robust graph learning scheme to learn reliable graphs from the real-world noisy data by adaptively removing noise and errors in the raw data.

**12. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> Learning graphs from data automatically have shown encouraging performance on clustering and semisupervised learning tasks.

**13. [Gene regulatory network inference from sparsely sampled noisy data](https://openalex.org/W3100379134)**

> While time series data are nowadays widely available, they are typically noisy, with low sampling frequency and overall small number of samples.

**14. [A Fast Density and Grid Based Clustering Method for Data With Arbitrary Shapes and Noise](https://openalex.org/W2549636757)**

> Clustering approach by fast search and find of density peaks and density-based spatial clustering of applications with noise, and so many other methods are reported to be capable of completing this task but are limited by their computation time of mutual distances between points or patterns.

**15. [A Fast Density and Grid Based Clustering Method for Data With Arbitrary Shapes and Noise](https://openalex.org/W2549636757)**

> Without the calculation of mutual distances, this paper presents an alternative method to fulfill clustering of data with any shape and noise even faster and with more efficiency.
