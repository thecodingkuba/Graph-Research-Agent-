# Which density-clustering mechanisms separate clusters and outliers as sampling density changes?

## Findings

“It can also be further postprocessed so that: (i) a normalized score of “outlierness” can be assigned to each data object, which unifies both the global and local perspectives of outliers into a single definition; and (ii) a “flat” (i.e., nonhierarchical) clustering solution composed of clusters extracted from local cuts through the cluster tree (possibly corresponding to different density thresholds) can be obtained, either in an unsupervised or in a semisupervised way.” [W2180566385](https://openalex.org/W2180566385)

“Density‐based clusters are separated from each other by contiguous regions of low density of objects.” [W4285781363](https://openalex.org/W4285781363)

“Data objects located in low‐density regions are typically considered noise or outliers.” [W4285781363](https://openalex.org/W4285781363)

## Research directions

Compare Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection with Flat clustering solution, measuring Normalized score of outlierness and cluster extraction. [W2180566385](https://openalex.org/W2180566385)

Compare Density‐based clustering with Low‐density regions, measuring Separation of clusters and outliers. [W4285781363](https://openalex.org/W4285781363)

## Open questions

- What is the impact of varying the number of nearest neighbors on the normalized score of outlierness?
- How does the ability to handle large variations in cluster density affect the performance of RNN-DBSCAN compared to DBSCAN?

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

**9. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**10. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).
