# Which density-clustering mechanisms separate clusters and outliers as sampling density changes?

## Findings

“RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.” [W2779640815](https://openalex.org/W2779640815)

“First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).” [W2779640815](https://openalex.org/W2779640815)

“Density‐based clusters are separated from each other by contiguous regions of low density of objects.” [W4285781363](https://openalex.org/W4285781363)

“Data objects located in low‐density regions are typically considered noise or outliers.” [W4285781363](https://openalex.org/W4285781363)

## Research directions

Compare RNN-DBSCAN with DBSCAN, measuring improved ability for handling large variations in cluster density (heterogeneous density). [W3128944770](https://openalex.org/W3128944770) [W4226060502](https://openalex.org/W4226060502)

Compare Hierarchical Density Estimates with classic model of density-contour clusters and trees, measuring complete clustering hierarchy composed of all possible density-based clusters following the nonparametric model adopted. [W4226060502](https://openalex.org/W4226060502) [W2779640815](https://openalex.org/W2779640815)

## Open questions

- What is the impact of varying cluster densities on the performance of RNN-DBSCAN compared to DBSCAN?
- How does the hierarchical density estimates method compare to the classic model in terms of handling different shapes of datasets?

## Source excerpts

**1. [Mean-shift outlier detection and filtering](https://openalex.org/W3128944770)**

> The mean-shift technique replaces every object by the mean of its k-nearest neighbors which essentially removes the effect of outliers before clustering without the need to know the outliers.

**2. [Mean-shift outlier detection and filtering](https://openalex.org/W3128944770)**

> Our experiments show that the proposed method works well regardless of the number of outliers in the data.

**3. [ECOD: Unsupervised Outlier Detection Using Empirical Cumulative Distribution Functions](https://openalex.org/W4226060502)**

> In a nutshell,ECODfirst estimates the underlying distribution of the input data in a nonparametric fashion by computing the empirical cumulative distribution per dimension of the data.ECODthen uses these empirical distributions to estimate tail probabilities per dimension for each data point.

**4. [ECOD: Unsupervised Outlier Detection Using Empirical Cumulative Distribution Functions](https://openalex.org/W4226060502)**

> Finally,ECODcomputes an outlier score of each data point by aggregating estimated tail probabilities across dimensions.

**5. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**6. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).

**7. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> However, for all its accolades, the DBSCAN still has limitations in terms of performance, its ability to detect clusters of varying densities, and its dependence on user input parameters.

**8. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> The main module consists of an algorithm to compute hierarchical estimates of the level sets of a density, following Hartigan’s classic model of density-contour clusters and trees.

**9. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> It provides as a result a complete clustering hierarchy composed of all possible density-based clusters following the nonparametric model adopted, for an infinite range of density thresholds.

**10. [Outlier detection using iterative adaptive mini-minimum spanning tree generation with applications on medical data](https://openalex.org/W4387638841)**

> For datasets containing different densities and taking on different shapes, our method can identify outliers without prior knowledge of outlier percentages.

**11. [Density‐based clustering](https://openalex.org/W4285781363)**

> Density‐based clusters are separated from each other by contiguous regions of low density of objects.

**12. [Density‐based clustering](https://openalex.org/W4285781363)**

> Data objects located in low‐density regions are typically considered noise or outliers.
