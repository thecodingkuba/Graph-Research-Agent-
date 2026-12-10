# How can density-based clustering recover irregularly shaped groups in noisy data?

## Findings

“RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.” [W2779640815](https://openalex.org/W2779640815)

“In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).” [W2996027253](https://openalex.org/W2996027253)

“It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.” [W4385757408](https://openalex.org/W4385757408)

“Finally, it uses GBs' density and -distance to plot the decision graph, employs DP algorithm to cluster them, and expands the clustering result to the original data.” [W4385757408](https://openalex.org/W4385757408)

## Research directions

Compare k-fingerprinting with PRF algorithm, measuring true positive rate (TPR) and false positive rate (FPR) of website fingerprinting technique. [W2269460187](https://openalex.org/W2269460187)

Compare Probabilistic Random Forest (PRF) with Random Forest (RF), measuring accuracy of the PRF algorithm compared to RF. [W2900872689](https://openalex.org/W2900872689)

## Open questions

- What is the optimal value of k in the k-fingerprinting method?
- How does the PRF algorithm handle different types of noise in data sets?

## Source excerpts

**1. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**2. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).

**3. [Robust Multi-View Clustering With Noisy Correspondence](https://openalex.org/W4400524870)**

> Moreover, RMCNC is a unified framework, which can deal with both partially view-aligned and NC problems in multi-view clustering.

**4. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).

**5. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.

**6. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> Finally, it uses GBs' density and -distance to plot the decision graph, employs DP algorithm to cluster them, and expands the clustering result to the original data.

**7. [k-fingerprinting: a Robust Scalable Website Fingerprinting Technique](https://openalex.org/W2269460187)**

> We can correctly determine which of 30 monitored hidden services a client is visiting with 85% true positive rate (TPR), a false positive rate (FPR) as low as 0.02%, from a world size of 100,000 unmonitored web pages.

**8. [Probabilistic Random Forest: A Machine Learning Algorithm for Noisy Data Sets](https://openalex.org/W2900872689)**

> To do so, the Probabilistic Random Forest (PRF) algorithm treats the features and labels as probability distribution functions, rather than deterministic quantities.

**9. [Probabilistic Random Forest: A Machine Learning Algorithm for Noisy Data Sets](https://openalex.org/W2900872689)**

> We perform a variety of experiments where we inject different types of noise into a data set and compare the accuracy of the PRF to that of RF.

**10. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> In this paper, we propose a novel robust graph learning scheme to learn reliable graphs from the real-world noisy data by adaptively removing noise and errors in the raw data.

**11. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> Extensive experiments on image/document clustering, object recognition, image shadow removal, and video background subtraction reveal that our model outperforms the previous state-of-the-art methods.
