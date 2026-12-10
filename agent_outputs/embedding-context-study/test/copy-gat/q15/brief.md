# Which density-clustering mechanisms separate clusters and outliers as sampling density changes?

## Findings

“Density‐based clusters are separated from each other by contiguous regions of low density of objects.” [W4285781363](https://openalex.org/W4285781363)

“Data objects located in low‐density regions are typically considered noise or outliers.” [W4285781363](https://openalex.org/W4285781363)

## Research directions

Compare RNN-DBSCAN with DBSCAN, measuring improved ability for handling large variations in cluster density (heterogeneous density). [W2779640815](https://openalex.org/W2779640815)

Compare KNN-BLOCK DBSCAN with DBSCAN, measuring fast clustering for large-scale data. [W2996027253](https://openalex.org/W2996027253)

## Open questions

- What is the impact of varying the k parameter in KNN-BLOCK DBSCAN on the clustering performance?
- How does the use of hierarchical density estimates in Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection affect the detection of outliers?

## Source excerpts

**1. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> However, for all its accolades, the DBSCAN still has limitations in terms of performance, its ability to detect clusters of varying densities, and its dependence on user input parameters.

**2. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> Finally, the analytical evaluation is presented based on the results found.

**3. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**4. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> First, problem complexity is reduced to the use of a single parameter (choice of k nearest neighbors), and second, an improved ability for handling large variations in cluster density (heterogeneous density).

**5. [Amplicon Sequence Variants Artificially Split Bacterial Genomes into Separate Clusters](https://openalex.org/W3186247356)**

> This research highlights the risk of splitting a single bacterial genome into separate clusters when ASVs are used to analyze 16S rRNA gene sequence data.

**6. [Amplicon Sequence Variants Artificially Split Bacterial Genomes into Separate Clusters](https://openalex.org/W3186247356)**

> Although there is also a risk of clustering ASVs from different species into the same OTU when using broad distance thresholds, these risks are of less concern than artificially splitting a genome into separate ASVs and OTUs.

**7. [Density‐based clustering](https://openalex.org/W4285781363)**

> Density‐based clusters are separated from each other by contiguous regions of low density of objects.

**8. [Density‐based clustering](https://openalex.org/W4285781363)**

> Data objects located in low‐density regions are typically considered noise or outliers.

**9. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> Such an algorithm generalizes and improves existing density-based clustering techniques with respect to different aspects.

**10. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> It can also be further postprocessed so that: (i) a normalized score of “outlierness” can be assigned to each data object, which unifies both the global and local perspectives of outliers into a single definition; and (ii) a “flat” (i.e., nonhierarchical) clustering solution composed of clusters extracted from local cuts through the cluster tree (possibly corresponding to different density thresholds) can be obtained, either in an unsupervised or in a semisupervised way.

**11. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).

**12. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> KNN-BLOCK DBSCAN uses a fast approximate kNN algorithm, namely, FLANN, to detect core-blocks (CBs), noncore-blocks, and noise-blocks within which all points have the same type, then a fast algorithm for merging CBs and assigning noncore points to proper clusters is also invented to speedup the clustering process.
