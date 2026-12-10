# Which density-clustering mechanisms separate clusters and outliers as sampling density changes?

## Findings

“The main module consists of an algorithm to compute hierarchical estimates of the level sets of a density, following Hartigan’s classic model of density-contour clusters and trees.” [W2180566385](https://openalex.org/W2180566385)

“It provides as a result a complete clustering hierarchy composed of all possible density-based clusters following the nonparametric model adopted, for an infinite range of density thresholds.” [W2180566385](https://openalex.org/W2180566385)

“Density‐based clusters are separated from each other by contiguous regions of low density of objects.” [W4285781363](https://openalex.org/W4285781363)

“RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.” [W2779640815](https://openalex.org/W2779640815)

“First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).” [W2779640815](https://openalex.org/W2779640815)

## Research directions

Compare RNN-DBSCAN with DBSCAN, measuring improved ability for handling large variations in cluster density (heterogeneous density). [W2779640815](https://openalex.org/W2779640815)

Compare Density-based clustering with contiguous regions of low density, measuring separation of clusters and outliers. [W2180566385](https://openalex.org/W2180566385) [W4285781363](https://openalex.org/W4285781363)

## Open questions

- How does the choice of k nearest neighbors in RNN-DBSCAN affect its performance in heterogeneous density environments?
- What is the impact of increasing the number of copies of the 16S rRNA gene on the number of ASVs in bacterial genomes?

## Source excerpts

**1. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> The main module consists of an algorithm to compute hierarchical estimates of the level sets of a density, following Hartigan’s classic model of density-contour clusters and trees.

**2. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> It provides as a result a complete clustering hierarchy composed of all possible density-based clusters following the nonparametric model adopted, for an infinite range of density thresholds.

**3. [Density‐based clustering](https://openalex.org/W4285781363)**

> Density‐based clusters are separated from each other by contiguous regions of low density of objects.

**4. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**5. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).

**6. [Amplicon Sequence Variants Artificially Split Bacterial Genomes into Separate Clusters](https://openalex.org/W3186247356)**

> However, ASVs and the use of overly narrow thresholds to identify OTUs increase the risk of splitting a single genome into separate clusters.

**7. [Amplicon Sequence Variants Artificially Split Bacterial Genomes into Separate Clusters](https://openalex.org/W3186247356)**

> As the number of copies of the 16S rRNA gene increased in a genome, the number of ASVs also increased.

**8. [OD-seq: outlier detection in multiple sequence alignments](https://openalex.org/W1936788844)**

> Outlier sequences are found by examining the average distance of each sequence to the rest.

**9. [OD-seq: outlier detection in multiple sequence alignments](https://openalex.org/W1936788844)**

> Anomalous average distances are then found using the interquartile range of the distribution of average distances or by bootstrapping them.

**10. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> However, for all its accolades, the DBSCAN still has limitations in terms of performance, its ability to detect clusters of varying densities, and its dependence on user input parameters.

**11. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> It provides the ability to handle outlier objects, detect clusters of different shapes, and disregard the need for prior knowledge about existing clusters in a dataset.
