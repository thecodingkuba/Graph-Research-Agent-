# Which density-clustering mechanisms separate clusters and outliers as sampling density changes?

## Findings

“Density‐based clusters are separated from each other by contiguous regions of low density of objects.” [W4285781363](https://openalex.org/W4285781363)

“Data objects located in low‐density regions are typically considered noise or outliers.” [W4285781363](https://openalex.org/W4285781363)

## Research directions

Compare RNN-DBSCAN with DBSCAN, measuring ability to detect clusters of varying densities. [W2779640815](https://openalex.org/W2779640815) [W3170382704](https://openalex.org/W3170382704)

Compare Hierarchical Density Estimates with None, measuring ability to detect clusters of varying densities. [W2180566385](https://openalex.org/W2180566385)

## Open questions

- What is the optimal choice of k nearest neighbors for RNN-DBSCAN?
- How does the number of ASVs relate to the number of copies of the 16S rRNA gene in a genome?

## Source excerpts

**1. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**2. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).

**3. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> However, for all its accolades, the DBSCAN still has limitations in terms of performance, its ability to detect clusters of varying densities, and its dependence on user input parameters.

**4. [Density‐based clustering](https://openalex.org/W4285781363)**

> Density‐based clusters are separated from each other by contiguous regions of low density of objects.

**5. [Density‐based clustering](https://openalex.org/W4285781363)**

> Data objects located in low‐density regions are typically considered noise or outliers.

**6. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> It provides as a result a complete clustering hierarchy composed of all possible density-based clusters following the nonparametric model adopted, for an infinite range of density thresholds.

**7. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> It can also be further postprocessed so that: (i) a normalized score of “outlierness” can be assigned to each data object, which unifies both the global and local perspectives of outliers into a single definition; and (ii) a “flat” (i.e., nonhierarchical) clustering solution composed of clusters extracted from local cuts through the cluster tree (possibly corresponding to different density thresholds) can be obtained, either in an unsupervised or in a semisupervised way.

**8. [Amplicon Sequence Variants Artificially Split Bacterial Genomes into Separate Clusters](https://openalex.org/W3186247356)**

> However, ASVs and the use of overly narrow thresholds to identify OTUs increase the risk of splitting a single genome into separate clusters.

**9. [Amplicon Sequence Variants Artificially Split Bacterial Genomes into Separate Clusters](https://openalex.org/W3186247356)**

> As the number of copies of the 16S rRNA gene increased in a genome, the number of ASVs also increased.
