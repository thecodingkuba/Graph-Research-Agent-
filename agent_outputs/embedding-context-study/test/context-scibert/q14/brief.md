# How can density-based clustering recover irregularly shaped groups in noisy data?

## Findings

“RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.” [W2779640815](https://openalex.org/W2779640815)

“It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.” [W4385757408](https://openalex.org/W4385757408)

“Finally, it uses GBs' density and -distance to plot the decision graph, employs DP algorithm to cluster them, and expands the clustering result to the original data.” [W4385757408](https://openalex.org/W4385757408)

## Research directions

Compare RNN-DBSCAN with KNN-BLOCK DBSCAN, measuring improved ability for handling large variations in cluster density (heterogeneous density). [W2779640815](https://openalex.org/W2779640815) [W2996027253](https://openalex.org/W2996027253)

Compare A Fast Granular-Ball-Based Density Peaks Clustering Algorithm with KNN-BLOCK DBSCAN, measuring high possibility of belonging to the same class. [W4385757408](https://openalex.org/W4385757408)

## Open questions

- How does RNN-DBSCAN's use of a single parameter (choice of k nearest neighbors) improve its performance?
- What is the role of neighbor points in determining the density distribution of a point in KNN-BLOCK DBSCAN?

## Source excerpts

**1. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**2. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).

**3. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).

**4. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.

**5. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> Finally, it uses GBs' density and -distance to plot the decision graph, employs DP algorithm to cluster them, and expands the clustering result to the original data.

**6. [Molecular Insights from Conformational Ensembles via Machine Learning](https://openalex.org/W2994669396)**

> Machine learning (ML) provides powerful dimensionality reduction tools.

**7. [Molecular Insights from Conformational Ensembles via Machine Learning](https://openalex.org/W2994669396)**

> We benchmark the performance of several methods, including neural networks, random forests, and principal component analysis, using a toy model with properties reminiscent of macromolecular behavior.

**8. [Gene regulatory network inference from sparsely sampled noisy data](https://openalex.org/W3100379134)**

> Benchmarked with both real and simulated time-series data covering many different gene regulatory networks, BINGO clearly and consistently outperforms state-of-the-art methods.

**9. [Gene regulatory network inference from sparsely sampled noisy data](https://openalex.org/W3100379134)**

> The novelty of BINGO lies in a nonparametric approach featuring statistical sampling of continuous gene expression profiles.

**10. [A Fast Density and Grid Based Clustering Method for Data With Arbitrary Shapes and Noise](https://openalex.org/W2549636757)**

> Clustering approach by fast search and find of density peaks and density-based spatial clustering of applications with noise, and so many other methods are reported to be capable of completing this task but are limited by their computation time of mutual distances between points or patterns.

**11. [A Fast Density and Grid Based Clustering Method for Data With Arbitrary Shapes and Noise](https://openalex.org/W2549636757)**

> Without the calculation of mutual distances, this paper presents an alternative method to fulfill clustering of data with any shape and noise even faster and with more efficiency.
