# How can density-based clustering recover irregularly shaped groups in noisy data?

## Findings

“RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.” [W2779640815](https://openalex.org/W2779640815)

“First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).” [W2779640815](https://openalex.org/W2779640815)

“It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.” [W4385757408](https://openalex.org/W4385757408)

“Finally, it uses GBs' density and -distance to plot the decision graph, employs DP algorithm to cluster them, and expands the clustering result to the original data.” [W4385757408](https://openalex.org/W4385757408)

## Research directions

Compare RNN-DBSCAN with DBSCAN, measuring improved ability for handling large variations in cluster density (heterogeneous density). [W2779640815](https://openalex.org/W2779640815)

Compare KNN-BLOCK DBSCAN with DBSCAN, measuring simple but fast approximate DBSCAN. [W2996027253](https://openalex.org/W2996027253)

## Open questions

- How does RNN-DBSCAN handle large variations in cluster density?
- What is the improvement of RNN-DBSCAN over DBSCAN in terms of parameter choice and handling density variations?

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

**8. [k-fingerprinting: a Robust Scalable Website Fingerprinting Technique](https://openalex.org/W2269460187)**

> We can correctly determine which of 30 monitored hidden services a client is visiting with 85% true positive rate (TPR), a false positive rate (FPR) as low as 0.02%, from a world size of 100,000 unmonitored web pages.

**9. [Multiplexed fluorescence microscopy reveals heterogeneity among stromal cells in mouse bone marrow sections](https://openalex.org/W2886736637)**

> By means of MELC multiplexing, we reveal heterogeneous expression of leptin receptor (LpR), BP-1, and VCAM-1 in the stromal network.

**10. [A Fast Density and Grid Based Clustering Method for Data With Arbitrary Shapes and Noise](https://openalex.org/W2549636757)**

> Clustering approach by fast search and find of density peaks and density-based spatial clustering of applications with noise, and so many other methods are reported to be capable of completing this task but are limited by their computation time of mutual distances between points or patterns.

**11. [A Fast Density and Grid Based Clustering Method for Data With Arbitrary Shapes and Noise](https://openalex.org/W2549636757)**

> It was successfully verified in clustering industrial data (e.g., DNA microarray data) and several benchmark datasets with different kinds of noise.
