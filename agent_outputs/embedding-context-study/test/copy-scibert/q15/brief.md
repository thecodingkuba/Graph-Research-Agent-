# Which density-clustering mechanisms separate clusters and outliers as sampling density changes?

## Findings

“The mean-shift technique replaces every object by the mean of its k-nearest neighbors which essentially removes the effect of outliers before clustering without the need to know the outliers.” [W3128944770](https://openalex.org/W3128944770)

“RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.” [W2779640815](https://openalex.org/W2779640815)

“First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).” [W2779640815](https://openalex.org/W2779640815)

“Density‐based clusters are separated from each other by contiguous regions of low density of objects.” [W4285781363](https://openalex.org/W4285781363)

“Data objects located in low‐density regions are typically considered noise or outliers.” [W4285781363](https://openalex.org/W4285781363)

## Research directions

Compare RNN-DBSCAN with DBSCAN, measuring improved ability for handling large variations in cluster density (heterogeneous density). [W3128944770](https://openalex.org/W3128944770) [W2779640815](https://openalex.org/W2779640815)

Compare Density-based clustering with contiguous regions of low density, measuring separated from each other. [W4285781363](https://openalex.org/W4285781363)

## Open questions

- What is the impact of varying the number of nearest neighbors on the performance of mean-shift outlier detection?
- How does the choice of k nearest neighbors in RNN-DBSCAN affect its ability to handle large variations in cluster density?

## Source excerpts

**1. [Mean-shift outlier detection and filtering](https://openalex.org/W3128944770)**

> The mean-shift technique replaces every object by the mean of its k-nearest neighbors which essentially removes the effect of outliers before clustering without the need to know the outliers.

**2. [Mean-shift outlier detection and filtering](https://openalex.org/W3128944770)**

> Our experiments show that the proposed method works well regardless of the number of outliers in the data.

**3. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**4. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).

**5. [Density‐based clustering](https://openalex.org/W4285781363)**

> Density‐based clusters are separated from each other by contiguous regions of low density of objects.

**6. [Density‐based clustering](https://openalex.org/W4285781363)**

> Data objects located in low‐density regions are typically considered noise or outliers.

**7. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> However, for all its accolades, the DBSCAN still has limitations in terms of performance, its ability to detect clusters of varying densities, and its dependence on user input parameters.

**8. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> Finally, the analytical evaluation is presented based on the results found.

**9. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> The main module consists of an algorithm to compute hierarchical estimates of the level sets of a density, following Hartigan’s classic model of density-contour clusters and trees.

**10. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> It provides as a result a complete clustering hierarchy composed of all possible density-based clusters following the nonparametric model adopted, for an infinite range of density thresholds.

**11. [SW1PerS: Sliding windows and 1-persistence scoring; discovering periodicity in gene expression time series data](https://openalex.org/W1803377658)**

> SW1PerS is shown to be the most shape-agnostic of the evaluated methods, and the only one to consistently classify damped signals as highly periodic.
