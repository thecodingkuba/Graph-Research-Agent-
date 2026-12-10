# Which density-clustering mechanisms separate clusters and outliers as sampling density changes?

## Findings

“It can also be further postprocessed so that: (i) a normalized score of “outlierness” can be assigned to each data object, which unifies both the global and local perspectives of outliers into a single definition; and (ii) a “flat” (i.e., nonhierarchical) clustering solution composed of clusters extracted from local cuts through the cluster tree (possibly corresponding to different density thresholds) can be obtained, either in an unsupervised or in a semisupervised way.” [W2180566385](https://openalex.org/W2180566385)

“Density‐based clusters are separated from each other by contiguous regions of low density of objects.” [W4285781363](https://openalex.org/W4285781363)

“Data objects located in low‐density regions are typically considered noise or outliers.” [W4285781363](https://openalex.org/W4285781363)

“The open research issues and challenges at the end will provide researchers with a clear path for the future of outlier detection methods.” [W2966559104](https://openalex.org/W2966559104)

“Global outliers fall outside the normal range for an entire dataset, whereas local outliers may fall within the normal range for the entire dataset, but outside the normal range for the surrounding data points.” [W3117098906](https://openalex.org/W3117098906)

## Research directions

Compare RNN-DBSCAN with DBSCAN, measuring ability to handle outlier objects and detect clusters of different densities. [W2779640815](https://openalex.org/W2779640815)

Compare Iterative Adaptive Mini-Minimum Spanning Tree with traditional outlier detection methods, measuring identification of outliers without prior knowledge of outlier percentages. [W3170382704](https://openalex.org/W3170382704)

## Open questions

- What are the specific conditions under which RNN-DBSCAN outperforms DBSCAN in terms of handling outlier objects and detecting clusters of different densities?
- How does the iterative adaptive mini-minimum spanning tree method improve upon traditional outlier detection methods in terms of identifying outliers without prior knowledge of outlier percentages?

## Source excerpts

**1. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> It can also be further postprocessed so that: (i) a normalized score of “outlierness” can be assigned to each data object, which unifies both the global and local perspectives of outliers into a single definition; and (ii) a “flat” (i.e., nonhierarchical) clustering solution composed of clusters extracted from local cuts through the cluster tree (possibly corresponding to different density thresholds) can be obtained, either in an unsupervised or in a semisupervised way.

**2. [Density‐based clustering](https://openalex.org/W4285781363)**

> Density‐based clusters are separated from each other by contiguous regions of low density of objects.

**3. [Density‐based clustering](https://openalex.org/W4285781363)**

> Data objects located in low‐density regions are typically considered noise or outliers.

**4. [Progress in Outlier Detection Techniques: A Survey](https://openalex.org/W2966559104)**

> The open research issues and challenges at the end will provide researchers with a clear path for the future of outlier detection methods.

**5. [A Review of Local Outlier Factor Algorithms for Outlier Detection in Big Data Streams](https://openalex.org/W3117098906)**

> Global outliers fall outside the normal range for an entire dataset, whereas local outliers may fall within the normal range for the entire dataset, but outside the normal range for the surrounding data points.

**6. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**7. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).

**8. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> It provides the ability to handle outlier objects, detect clusters of different shapes, and disregard the need for prior knowledge about existing clusters in a dataset.

**9. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> However, for all its accolades, the DBSCAN still has limitations in terms of performance, its ability to detect clusters of varying densities, and its dependence on user input parameters.

**10. [Outlier detection using iterative adaptive mini-minimum spanning tree generation with applications on medical data](https://openalex.org/W4387638841)**

> For datasets containing different densities and taking on different shapes, our method can identify outliers without prior knowledge of outlier percentages.

**11. [Clustering Data Streams Based on Shared Density between Micro-Clusters](https://openalex.org/W2343620495)**

> However, information about density in the area between micro-clusters is not preserved in the online process and reclustering is based on possibly inaccurate assumptions about the distribution of data within and between micro-clusters (e.g., uniform or Gaussian).

**12. [Clustering Data Streams Based on Shared Density between Micro-Clusters](https://openalex.org/W2343620495)**

> The density information in this graph is then exploited for reclustering based on actual density between adjacent micro-clusters.
