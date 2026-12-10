# Which density-clustering mechanisms separate clusters and outliers as sampling density changes?

## Findings

“Density‐based clusters are separated from each other by contiguous regions of low density of objects.” [W4285781363](https://openalex.org/W4285781363)

“Data objects located in low‐density regions are typically considered noise or outliers.” [W4285781363](https://openalex.org/W4285781363)

## Research directions

Compare Density-based clustering with contiguous regions of low density, measuring separate clusters and outliers. [W3170382704](https://openalex.org/W3170382704) [W2779640815](https://openalex.org/W2779640815)

Compare KNN-BLOCK DBSCAN with fast approximate kNN algorithm, measuring fast clustering for large-scale data. [W2996027253](https://openalex.org/W2996027253)

## Open questions

- What is the impact of varying the number of nearest neighbors (k) on the performance of density-based clustering algorithms?
- How does the choice of density threshold affect the separation of clusters and outliers in density-based clustering?

## Source excerpts

**1. [Mean-shift outlier detection and filtering](https://openalex.org/W3128944770)**

> The mean-shift technique replaces every object by the mean of its k-nearest neighbors which essentially removes the effect of outliers before clustering without the need to know the outliers.

**2. [Mean-shift outlier detection and filtering](https://openalex.org/W3128944770)**

> Our experiments show that the proposed method works well regardless of the number of outliers in the data.

**3. [ECOD: Unsupervised Outlier Detection Using Empirical Cumulative Distribution Functions](https://openalex.org/W4226060502)**

> In a nutshell,ECODfirst estimates the underlying distribution of the input data in a nonparametric fashion by computing the empirical cumulative distribution per dimension of the data.ECODthen uses these empirical distributions to estimate tail probabilities per dimension for each data point.

**4. [ECOD: Unsupervised Outlier Detection Using Empirical Cumulative Distribution Functions](https://openalex.org/W4226060502)**

> Finally,ECODcomputes an outlier score of each data point by aggregating estimated tail probabilities across dimensions.

**5. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> It can also be further postprocessed so that: (i) a normalized score of “outlierness” can be assigned to each data object, which unifies both the global and local perspectives of outliers into a single definition; and (ii) a “flat” (i.e., nonhierarchical) clustering solution composed of clusters extracted from local cuts through the cluster tree (possibly corresponding to different density thresholds) can be obtained, either in an unsupervised or in a semisupervised way.

**6. [Density‐based clustering](https://openalex.org/W4285781363)**

> Density‐based clusters are separated from each other by contiguous regions of low density of objects.

**7. [Density‐based clustering](https://openalex.org/W4285781363)**

> Data objects located in low‐density regions are typically considered noise or outliers.

**8. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> It provides the ability to handle outlier objects, detect clusters of different shapes, and disregard the need for prior knowledge about existing clusters in a dataset.

**9. [SW1PerS: Sliding windows and 1-persistence scoring; discovering periodicity in gene expression time series data](https://openalex.org/W1803377658)**

> SW1PerS is shown to be the most shape-agnostic of the evaluated methods, and the only one to consistently classify damped signals as highly periodic.

**10. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).

**11. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> KNN-BLOCK DBSCAN uses a fast approximate kNN algorithm, namely, FLANN, to detect core-blocks (CBs), noncore-blocks, and noise-blocks within which all points have the same type, then a fast algorithm for merging CBs and assigning noncore points to proper clusters is also invented to speedup the clustering process.

**12. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**13. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).

**14. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.
