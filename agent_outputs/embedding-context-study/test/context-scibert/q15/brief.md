# Which density-clustering mechanisms separate clusters and outliers as sampling density changes?

## Findings

“The mean-shift technique replaces every object by the mean of its k-nearest neighbors which essentially removes the effect of outliers before clustering without the need to know the outliers.” [W3128944770](https://openalex.org/W3128944770)

“RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.” [W2779640815](https://openalex.org/W2779640815)

“First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).” [W2779640815](https://openalex.org/W2779640815)

“It provides the ability to handle outlier objects, detect clusters of different shapes, and disregard the need for prior knowledge about existing clusters in a dataset.” [W3170382704](https://openalex.org/W3170382704)

“Density‐based clusters are separated from each other by contiguous regions of low density of objects.” [W4285781363](https://openalex.org/W4285781363)

## Research directions

Compare RNN-DBSCAN with DBSCAN, measuring improved ability for handling large variations in cluster density (heterogeneous density). [W3128944770](https://openalex.org/W3128944770) [W2779640815](https://openalex.org/W2779640815)

Compare mean-shift with unknown, measuring removes the effect of outliers before clustering. [W3128944770](https://openalex.org/W3128944770)

## Open questions

- What is the specific mechanism by which RNN-DBSCAN handles large variations in cluster density?
- How does mean-shift effectively remove the effect of outliers without needing prior knowledge of them?

## Source excerpts

**1. [Mean-shift outlier detection and filtering](https://openalex.org/W3128944770)**

> The mean-shift technique replaces every object by the mean of its k-nearest neighbors which essentially removes the effect of outliers before clustering without the need to know the outliers.

**2. [Mean-shift outlier detection and filtering](https://openalex.org/W3128944770)**

> Our experiments show that the proposed method works well regardless of the number of outliers in the data.

**3. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**4. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).

**5. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> It provides the ability to handle outlier objects, detect clusters of different shapes, and disregard the need for prior knowledge about existing clusters in a dataset.

**6. [Density‐based clustering](https://openalex.org/W4285781363)**

> Density‐based clusters are separated from each other by contiguous regions of low density of objects.

**7. [Density‐based clustering](https://openalex.org/W4285781363)**

> Data objects located in low‐density regions are typically considered noise or outliers.

**8. [The Complete Female- and Male-Transmitted Mitochondrial Genome of Meretrix lamarckii](https://openalex.org/W2338727825)**

> Finally, the analysis of inter-sex genetic variability shows that DUI species form two separate clusters, namely Unionidae and Mytilidae+Veneridae; this dichotomy is probably due to different DUI regimes acting on separate taxa.

**9. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> The main module consists of an algorithm to compute hierarchical estimates of the level sets of a density, following Hartigan’s classic model of density-contour clusters and trees.

**10. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> It provides as a result a complete clustering hierarchy composed of all possible density-based clusters following the nonparametric model adopted, for an infinite range of density thresholds.
