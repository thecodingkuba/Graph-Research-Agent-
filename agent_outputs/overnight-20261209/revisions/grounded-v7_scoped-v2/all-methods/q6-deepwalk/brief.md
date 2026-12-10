# How do approximate nearest-neighbor indexes trade search accuracy for query time in high-dimensional embeddings?

## Findings

“RaBitQ guarantees a sharp theoretical error bound and provides good empirical accuracy at the same time.” [W4399175194](https://openalex.org/W4399175194)

“Extensive experiments on real-world datasets confirm that (1) our method outperforms PQ and its variants in terms of accuracy-efficiency trade-off by a clear margin and (2) its empirical performance is well-aligned with our theoretical analysis.” [W4399175194](https://openalex.org/W4399175194)

“Notably, query-aware bucket partition can be easily implemented so that query performance is guaranteed.” [W2294518132](https://openalex.org/W2294518132)

“Our theoretical studies show that QALSH enjoys a guarantee on query quality.” [W2294518132](https://openalex.org/W2294518132)

“PQ Fast Scan has the exact same accuracy as PQ, while having 4 to 6 times lower response time (e.g., for 25 million vectors, scan time is reduced from 74ms to 13ms).” [W2204555070](https://openalex.org/W2204555070)

## Research directions

Compare Product Quantization Fast Scan (PQ Fast Scan) with Product Quantization (PQ), measuring reduced response time and improved accuracy for vector queries, with PQ Fast Scan having 4 to 6 times lower response time for 25 million 256. [W2204555070](https://openalex.org/W2204555070) [W4381610063](https://openalex.org/W4381610063)

Compare SeRF (Segment Graph for Range-Filtering Approximate Nearest Neighbor Search) with Single ANNS index, measuring lossless compression of n ANNS indexes, reducing indexing cost by a factor of Ω(n). [W4393183654](https://openalex.org/W4393183654)

## Open questions

- What is the theoretical guarantee on nearest neighbor search when the query is not indexed in the database for navigating spreading-out graph (NSG)?
- How does the segment graph (SeRF) structure improve query performance when the query range width shifts?

## Source excerpts

**1. [RaBitQ: Quantizing High-Dimensional Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search](https://openalex.org/W4399175194)**

> RaBitQ guarantees a sharp theoretical error bound and provides good empirical accuracy at the same time.

**2. [RaBitQ: Quantizing High-Dimensional Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search](https://openalex.org/W4399175194)**

> Extensive experiments on real-world datasets confirm that (1) our method outperforms PQ and its variants in terms of accuracy-efficiency trade-off by a clear margin and (2) its empirical performance is well-aligned with our theoretical analysis.

**3. [A comprehensive survey and experimental comparison of graph-based approximate nearest neighbor search](https://openalex.org/W3128793550)**

> Such algorithms aim to provide effective, efficient solutions for retrieving the nearest neighbors for a given query.

**4. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> A scalable ANNS algorithm should be both memory-efficient and fast.

**5. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> Recently, some graph-based methods have been proposed to reduce indexing complexity by approximating the traditional graphs; these methods have achieved revolutionary performance on million-scale datasets.

**6. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> Specifically, we propose a novel pruning strategy to produce SSGs from the complete graph.

**7. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> However, we find there are several limitations with NSG: 1) NSG has no theoretical guarantee on nearest neighbor search when the query is not indexed in the database; and 2) NSG is too sparse which harms the search performance.

**8. [Query-aware locality-sensitive hashing for approximate nearest neighbor search](https://openalex.org/W2294518132)**

> Notably, query-aware bucket partition can be easily implemented so that query performance is guaranteed.

**9. [Query-aware locality-sensitive hashing for approximate nearest neighbor search](https://openalex.org/W2294518132)**

> Our theoretical studies show that QALSH enjoys a guarantee on query quality.

**10. [Approximate Nearest Neighbor Search on High Dimensional Data — Experiments, Analyses, and Improvement](https://openalex.org/W2963265099)**

> In this paper, we conduct a comprehensive experimental evaluation of many state-of-the-art methods for approximate nearest neighbor search.

**11. [Approximate Nearest Neighbor Search on High Dimensional Data — Experiments, Analyses, and Improvement](https://openalex.org/W2963265099)**

> Our study (1) is cross-disciplinary (i.e., including 19 algorithms in different domains, and from practitioners) and (2) has evaluated a diverse range of settings, including 20 datasets, several evaluation metrics, and different query workloads.

**12. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> In this paper, we present Starling, an I/O-efficient disk-resident graph index framework that optimizes data layout and search strategy within the segment.

**13. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> It has two primary components: (1) a data layout incorporating an in-memory navigation graph and a reordered disk-based graph with enhanced locality, reducing the search path length and minimizing disk bandwidth wastage; and (2) a block search strategy designed to minimize costly disk I/O operations during vector query execution.

**14. [Cache locality is not enough: high-performance nearest neighbor search with product quantization fast scan](https://openalex.org/W2204555070)**

> PQ Fast Scan has the exact same accuracy as PQ, while having 4 to 6 times lower response time (e.g., for 25 million vectors, scan time is reduced from 74ms to 13ms).

**15. [Cache locality is not enough: high-performance nearest neighbor search with product quantization fast scan](https://openalex.org/W2204555070)**

> PQ represents high-dimensional vectors (e.g., image descriptors) by compact codes.

**16. [SeRF: Segment Graph for Range-Filtering Approximate Nearest Neighbor Search](https://openalex.org/W4393183654)**

> Existing approaches suffer from a rapidly degrading query performance when the query range width shifts.

**17. [SeRF: Segment Graph for Range-Filtering Approximate Nearest Neighbor Search](https://openalex.org/W4393183654)**

> To overcome these challenges, for the query range contains all attribute values smaller than a user-provided threshold, we design a structure called the segment graph whose index time and size are the same as a single ANNS index, yet can losslessly compress the n ANNS indexes, reducing the indexing cost by a factor of Ω(n).

**18. [EFANNA : An Extremely Fast Approximate Nearest Neighbor Search Algorithm Based on kNN Graph](https://openalex.org/W2526367648)**

> Recently, the graph based methods have drawn considerable attention.

**19. [EFANNA : An Extremely Fast Approximate Nearest Neighbor Search Algorithm Based on kNN Graph](https://openalex.org/W2526367648)**

> 2) Constructing a $k$NN graph is time consuming.

**20. [Towards Efficient Index Construction and Approximate Nearest Neighbor Search in High-Dimensional Spaces](https://openalex.org/W4381610063)**

> The LSH-based methods can be costly to reach high query quality due to the hash-boundary issues, while the graph-based methods can achieve better query performance by greedy expansion in an approximate proximity graph (APG).

**21. [Towards Efficient Index Construction and Approximate Nearest Neighbor Search in High-Dimensional Spaces](https://openalex.org/W4381610063)**

> A high-quality entry point selection technique and an LSH-based pruning condition are developed to accelerate index construction and query processing by reducing the number of points to be accessed during the search.

**22. [GGNN: Graph-Based GPU Nearest Neighbor Search](https://openalex.org/W2992678377)**

> Since PQT (Wiescholleket al., 2016), FAISS (Johnsonet al., 2021), and SONG (Zhaoet al., 2020) started to leverage the massive parallelism offered by GPUs, GPU-based implementations are a crucial resource for today’s state-of-the-art ANN methods.

**23. [GGNN: Graph-Based GPU Nearest Neighbor Search](https://openalex.org/W2992678377)**

> While most of these methods allow for faster queries, less emphasis is devoted to accelerating the construction of the underlying index structures.

**24. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> Recent advances in graph-based indices have made it possible to index and search billion-point datasets with high recall and millisecond-level latency on a single commodity machine with an SSD.

**25. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.
