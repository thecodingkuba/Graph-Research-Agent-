# Which density-clustering mechanisms separate clusters and outliers as sampling density changes?

## Findings

“It can also be further postprocessed so that: (i) a normalized score of “outlierness” can be assigned to each data object, which unifies both the global and local perspectives of outliers into a single definition; and (ii) a “flat” (i.e., nonhierarchical) clustering solution composed of clusters extracted from local cuts through the cluster tree (possibly corresponding to different density thresholds) can be obtained, either in an unsupervised or in a semisupervised way.” [W2180566385](https://openalex.org/W2180566385)

“It provides the ability to handle outlier objects, detect clusters of different shapes, and disregard the need for prior knowledge about existing clusters in a dataset.” [W3170382704](https://openalex.org/W3170382704)

“However, for all its accolades, the DBSCAN still has limitations in terms of performance, its ability to detect clusters of varying densities, and its dependence on user input parameters.” [W3170382704](https://openalex.org/W3170382704)

## Research directions

Compare KNN-BLOCK DBSCAN with traditional DBSCAN, measuring improved performance in handling clusters of varying densities and reducing the need for user input parameters. [W2996027253](https://openalex.org/W2996027253)

Compare SW1PerS with other shape-agnostic methods, measuring consistent classification of damped signals as highly periodic. [W1803377658](https://openalex.org/W1803377658)

## Open questions

- How does the choice of density threshold affect the performance of KNN-BLOCK DBSCAN?
- What is the impact of varying the window size in SW1PerS on its ability to classify gene expression time series data?

## Source excerpts

**1. [Hierarchical Density Estimates for Data Clustering, Visualization, and Outlier Detection](https://openalex.org/W2180566385)**

> It can also be further postprocessed so that: (i) a normalized score of “outlierness” can be assigned to each data object, which unifies both the global and local perspectives of outliers into a single definition; and (ii) a “flat” (i.e., nonhierarchical) clustering solution composed of clusters extracted from local cuts through the cluster tree (possibly corresponding to different density thresholds) can be obtained, either in an unsupervised or in a semisupervised way.

**2. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).

**3. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> KNN-BLOCK DBSCAN uses a fast approximate kNN algorithm, namely, FLANN, to detect core-blocks (CBs), noncore-blocks, and noise-blocks within which all points have the same type, then a fast algorithm for merging CBs and assigning noncore points to proper clusters is also invented to speedup the clustering process.

**4. [Amplicon Sequence Variants Artificially Split Bacterial Genomes into Separate Clusters](https://openalex.org/W3186247356)**

> This research highlights the risk of splitting a single bacterial genome into separate clusters when ASVs are used to analyze 16S rRNA gene sequence data.

**5. [Amplicon Sequence Variants Artificially Split Bacterial Genomes into Separate Clusters](https://openalex.org/W3186247356)**

> Although there is also a risk of clustering ASVs from different species into the same OTU when using broad distance thresholds, these risks are of less concern than artificially splitting a genome into separate ASVs and OTUs.

**6. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> It provides the ability to handle outlier objects, detect clusters of different shapes, and disregard the need for prior knowledge about existing clusters in a dataset.

**7. [Comparative Analysis Review of Pioneering DBSCAN and Successive Density-Based Clustering Algorithms](https://openalex.org/W3170382704)**

> However, for all its accolades, the DBSCAN still has limitations in terms of performance, its ability to detect clusters of varying densities, and its dependence on user input parameters.

**8. [SW1PerS: Sliding windows and 1-persistence scoring; discovering periodicity in gene expression time series data](https://openalex.org/W1803377658)**

> SW1PerS is shown to be the most shape-agnostic of the evaluated methods, and the only one to consistently classify damped signals as highly periodic.

**9. [OD-seq: outlier detection in multiple sequence alignments](https://openalex.org/W1936788844)**

> Outlier sequences are found by examining the average distance of each sequence to the rest.

**10. [OD-seq: outlier detection in multiple sequence alignments](https://openalex.org/W1936788844)**

> Anomalous average distances are then found using the interquartile range of the distribution of average distances or by bootstrapping them.
