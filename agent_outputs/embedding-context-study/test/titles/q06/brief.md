# How do approximate nearest-neighbor indexes trade search accuracy for query time in high-dimensional embeddings?

## Findings

“RaBitQ guarantees a sharp theoretical error bound and provides good empirical accuracy at the same time.” [W4399175194](https://openalex.org/W4399175194)

“Extensive experiments on real-world datasets confirm that (1) our method outperforms PQ and its variants in terms of accuracy-efficiency trade-off by a clear margin and (2) its empirical performance is well-aligned with our theoretical analysis.” [W4399175194](https://openalex.org/W4399175194)

“Starting the search from the upper layer together with utilizing the scale separation boosts the performance compared to NSW and allows a logarithmic complexity scaling.” [W2963469388](https://openalex.org/W2963469388)

“PQ computes distances to neighbors using cache-resident lookup tables, thus its performance remains limited by (i) the many cache accesses that the algorithm requires, and (ii) its inability to leverage SIMD instructions available on modern CPUs.” [W2204555070](https://openalex.org/W2204555070)

“Recent advances in graph-based indices have made it possible to index and search billion-point datasets with high recall and millisecond-level latency on a single commodity machine with an SSD.” [W3160873191](https://openalex.org/W3160873191)

## Research directions

Compare Product Quantization Fast Scan with Product Quantization, measuring response time reduction by 4-6 times for 25 million vectors from 74ms to 13ms. [W2204555070](https://openalex.org/W2204555070)

Compare Hierarchical Navigable Small World Graphs with Navigating Spreading-Out Graph, measuring logarithmic complexity scaling compared to NSW. [W2963469388](https://openalex.org/W2963469388)

## Open questions

- What is the impact of clustering structure on the success of nearest neighbor methods in prediction?
- How does the theoretical error bound of RaBitQ compare to other methods in terms of accuracy-efficiency trade-off?

## Source excerpts

**1. [RaBitQ: Quantizing High-Dimensional Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search](https://openalex.org/W4399175194)**

> RaBitQ guarantees a sharp theoretical error bound and provides good empirical accuracy at the same time.

**2. [RaBitQ: Quantizing High-Dimensional Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search](https://openalex.org/W4399175194)**

> Extensive experiments on real-world datasets confirm that (1) our method outperforms PQ and its variants in terms of accuracy-efficiency trade-off by a clear margin and (2) its empirical performance is well-aligned with our theoretical analysis.

**3. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> A scalable ANNS algorithm should be both memory-efficient and fast.

**4. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> Recently, some graph-based methods have been proposed to reduce indexing complexity by approximating the traditional graphs; these methods have achieved revolutionary performance on million-scale datasets.

**5. [EFANNA : An Extremely Fast Approximate Nearest Neighbor Search Algorithm Based on kNN Graph](https://openalex.org/W2526367648)**

> Recently, the graph based methods have drawn considerable attention.

**6. [EFANNA : An Extremely Fast Approximate Nearest Neighbor Search Algorithm Based on kNN Graph](https://openalex.org/W2526367648)**

> 2) Constructing a $k$NN graph is time consuming.

**7. [Towards Efficient Index Construction and Approximate Nearest Neighbor Search in High-Dimensional Spaces](https://openalex.org/W4381610063)**

> The LSH-based methods can be costly to reach high query quality due to the hash-boundary issues, while the graph-based methods can achieve better query performance by greedy expansion in an approximate proximity graph (APG).

**8. [Towards Efficient Index Construction and Approximate Nearest Neighbor Search in High-Dimensional Spaces](https://openalex.org/W4381610063)**

> A high-quality entry point selection technique and an LSH-based pruning condition are developed to accelerate index construction and query processing by reducing the number of points to be accessed during the search.

**9. [High-Dimensional Approximate Nearest Neighbor Search: with Reliable and Efficient Distance Comparison Operations](https://openalex.org/W4381329139)**

> For each operation, it scans full dimensions of an object and thus, runs in linear time wrt the dimensionality.

**10. [Approximate Nearest Neighbor Search on High Dimensional Data — Experiments, Analyses, and Improvement](https://openalex.org/W2963265099)**

> Because exact searching results are not efficient for a high-dimensional space, a lot of efforts have turned to approximate nearest neighbor search.

**11. [Approximate Nearest Neighbor Search on High Dimensional Data — Experiments, Analyses, and Improvement](https://openalex.org/W2963265099)**

> Furthermore, we propose a new method that achieves both high query efficiency and high recall empirically on majority of the datasets under a wide range of settings.

**12. [Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs](https://openalex.org/W2963469388)**

> Hierarchical NSW incrementally builds a multi-layer structure consisting of a hierarchical set of proximity graphs (layers) for nested subsets of the stored elements.

**13. [Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs](https://openalex.org/W2963469388)**

> Starting the search from the upper layer together with utilizing the scale separation boosts the performance compared to NSW and allows a logarithmic complexity scaling.

**14. [Cache locality is not enough: high-performance nearest neighbor search with product quantization fast scan](https://openalex.org/W2204555070)**

> PQ computes distances to neighbors using cache-resident lookup tables, thus its performance remains limited by (i) the many cache accesses that the algorithm requires, and (ii) its inability to leverage SIMD instructions available on modern CPUs.

**15. [Cache locality is not enough: high-performance nearest neighbor search with product quantization fast scan](https://openalex.org/W2204555070)**

> PQ Fast Scan has the exact same accuracy as PQ, while having 4 to 6 times lower response time (e.g., for 25 million vectors, scan time is reduced from 74ms to 13ms).

**16. [A Survey on Locality Sensitive Hashing Algorithms and their Applications](https://openalex.org/W3131198547)**

> Locality Sensitive Hashing (LSH) is one of the most popular techniques for finding approximate nearest neighbor searches in high-dimensional spaces.

**17. [A Survey on Locality Sensitive Hashing Algorithms and their Applications](https://openalex.org/W3131198547)**

> The main benefits of LSH are its sub-linear query performance and theoretical guarantees on the query accuracy.

**18. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> To address above problems, we propose the satellite system graphs (SSG) and a practical variant NSSG.

**19. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> Each node in the graph builds effective connections to its neighborhood omnidirectionally, whereupon we derive SSG's excellent theoretical properties for both indexed and unindexed queries.

**20. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> Recent advances in graph-based indices have made it possible to index and search billion-point datasets with high recall and millisecond-level latency on a single commodity machine with an SSD.

**21. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> To overcome this drawback, the current industry practice for manifesting updates into such indices is to periodically re-build these indices, which can be prohibitively expensive.

**22. [Explaining the Success of Nearest Neighbor Methods in Prediction](https://openalex.org/W4301265533)**

> In such settings in which we assume very little structure, what enables successful prediction is smoothness in the function being estimated for regression, and a low probability of landing near the decision boundary for classification.

**23. [Explaining the Success of Nearest Neighbor Methods in Prediction](https://openalex.org/W4301265533)**

> In these case studies, clustering structure, which is easier to verify in data and more readily interpretable by practitioners, enables successful prediction.

**24. [Improved Deep Hashing With Soft Pairwise Similarity for Multi-Label Image Retrieval](https://openalex.org/W2966218308)**

> In this paper, an improved deep hashing method is proposed to enhance the ability of multi-label image retrieval.

**25. [Improved Deep Hashing With Soft Pairwise Similarity for Multi-Label Image Retrieval](https://openalex.org/W2966218308)**

> We introduce a pairwise quantified similarity calculated on the normalized semantic labels.
