# How do approximate nearest-neighbor indexes trade search accuracy for query time in high-dimensional embeddings?

## Findings

“A scalable ANNS algorithm should be both memory-efficient and fast.” [W2963284996](https://openalex.org/W2963284996)

“Among them, navigating spreading-out graph (NSG) provides fine theoretical analysis and achieves state-of-the-art performance.” [W3136183693](https://openalex.org/W3136183693)

“The LSH-based methods can be costly to reach high query quality due to the hash-boundary issues, while the graph-based methods can achieve better query performance by greedy expansion in an approximate proximity graph (APG).” [W4381610063](https://openalex.org/W4381610063)

“PQ computes distances to neighbors using cache-resident lookup tables, thus its performance remains limited by (i) the many cache accesses that the algorithm requires, and (ii) its inability to leverage SIMD instructions available on modern CPUs.” [W2204555070](https://openalex.org/W2204555070)

“Since PQT (Wiescholleket al., 2016), FAISS (Johnsonet al., 2021), and SONG (Zhaoet al., 2020) started to leverage the massive parallelism offered by GPUs, GPU-based implementations are a crucial resource for today’s state-of-the-art ANN methods.” [W2992678377](https://openalex.org/W2992678377)

## Research directions

Compare PQ Fast Scan with PQ (Product Quantization), measuring response time reduction by 4-6 times for 25 million vectors from 74ms to 13ms. [W2204555070](https://openalex.org/W2204555070)

Compare ADSampling with DCOs (Distance Comparison Operations), measuring reduces the number of points to be accessed during the search. [W4381329139](https://openalex.org/W4381329139)

## Open questions

- What is the theoretical error bound of RaBitQ and how does it compare to PQ in terms of accuracy and efficiency?
- How does the segment graph in SeRF index time and size compare to a single ANNS index for query ranges containing all attribute values smaller than a user-provided threshold?

## Source excerpts

**1. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> A scalable ANNS algorithm should be both memory-efficient and fast.

**2. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> Recently, some graph-based methods have been proposed to reduce indexing complexity by approximating the traditional graphs; these methods have achieved revolutionary performance on million-scale datasets.

**3. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> However, we find there are several limitations with NSG: 1) NSG has no theoretical guarantee on nearest neighbor search when the query is not indexed in the database; and 2) NSG is too sparse which harms the search performance.

**4. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> Among them, navigating spreading-out graph (NSG) provides fine theoretical analysis and achieves state-of-the-art performance.

**5. [EFANNA : An Extremely Fast Approximate Nearest Neighbor Search Algorithm Based on kNN Graph](https://openalex.org/W2526367648)**

> Recently, the graph based methods have drawn considerable attention.

**6. [EFANNA : An Extremely Fast Approximate Nearest Neighbor Search Algorithm Based on kNN Graph](https://openalex.org/W2526367648)**

> 2) Constructing a $k$NN graph is time consuming.

**7. [Approximate Nearest Neighbor Search on High Dimensional Data — Experiments, Analyses, and Improvement](https://openalex.org/W2963265099)**

> In this paper, we conduct a comprehensive experimental evaluation of many state-of-the-art methods for approximate nearest neighbor search.

**8. [Approximate Nearest Neighbor Search on High Dimensional Data — Experiments, Analyses, and Improvement](https://openalex.org/W2963265099)**

> Our study (1) is cross-disciplinary (i.e., including 19 algorithms in different domains, and from practitioners) and (2) has evaluated a diverse range of settings, including 20 datasets, several evaluation metrics, and different query workloads.

**9. [Towards Efficient Index Construction and Approximate Nearest Neighbor Search in High-Dimensional Spaces](https://openalex.org/W4381610063)**

> The LSH-based methods can be costly to reach high query quality due to the hash-boundary issues, while the graph-based methods can achieve better query performance by greedy expansion in an approximate proximity graph (APG).

**10. [Towards Efficient Index Construction and Approximate Nearest Neighbor Search in High-Dimensional Spaces](https://openalex.org/W4381610063)**

> A high-quality entry point selection technique and an LSH-based pruning condition are developed to accelerate index construction and query processing by reducing the number of points to be accessed during the search.

**11. [High-Dimensional Approximate Nearest Neighbor Search: with Reliable and Efficient Distance Comparison Operations](https://openalex.org/W4381329139)**

> We observe that in high-dimensional space, the time consumption of nearly all AKNN algorithms is dominated by that of the distance comparison operations (DCOs).

**12. [High-Dimensional Approximate Nearest Neighbor Search: with Reliable and Efficient Distance Comparison Operations](https://openalex.org/W4381329139)**

> To speed it up, we propose a randomized algorithm named ADSampling which runs in logarithmic time wrt the dimensionality for the majority of DCOs and succeeds with high probability.

**13. [RaBitQ: Quantizing High-Dimensional Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search](https://openalex.org/W4399175194)**

> RaBitQ guarantees a sharp theoretical error bound and provides good empirical accuracy at the same time.

**14. [RaBitQ: Quantizing High-Dimensional Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search](https://openalex.org/W4399175194)**

> Extensive experiments on real-world datasets confirm that (1) our method outperforms PQ and its variants in terms of accuracy-efficiency trade-off by a clear margin and (2) its empirical performance is well-aligned with our theoretical analysis.

**15. [Cache locality is not enough: high-performance nearest neighbor search with product quantization fast scan](https://openalex.org/W2204555070)**

> PQ computes distances to neighbors using cache-resident lookup tables, thus its performance remains limited by (i) the many cache accesses that the algorithm requires, and (ii) its inability to leverage SIMD instructions available on modern CPUs.

**16. [Cache locality is not enough: high-performance nearest neighbor search with product quantization fast scan](https://openalex.org/W2204555070)**

> PQ Fast Scan has the exact same accuracy as PQ, while having 4 to 6 times lower response time (e.g., for 25 million vectors, scan time is reduced from 74ms to 13ms).

**17. [A Survey on Locality Sensitive Hashing Algorithms and their Applications](https://openalex.org/W3131198547)**

> Locality Sensitive Hashing (LSH) is one of the most popular techniques for finding approximate nearest neighbor searches in high-dimensional spaces.

**18. [A Survey on Locality Sensitive Hashing Algorithms and their Applications](https://openalex.org/W3131198547)**

> The main benefits of LSH are its sub-linear query performance and theoretical guarantees on the query accuracy.

**19. [SeRF: Segment Graph for Range-Filtering Approximate Nearest Neighbor Search](https://openalex.org/W4393183654)**

> The query performance can be optimized by a solution that builds an ANNS index for every possible query range; however, the index time and index size become prohibitive -- the number of query ranges is quadratic to the number n of data vectors.

**20. [SeRF: Segment Graph for Range-Filtering Approximate Nearest Neighbor Search](https://openalex.org/W4393183654)**

> To overcome these challenges, for the query range contains all attribute values smaller than a user-provided threshold, we design a structure called the segment graph whose index time and size are the same as a single ANNS index, yet can losslessly compress the n ANNS indexes, reducing the indexing cost by a factor of Ω(n).

**21. [ACORN: Performant and Predicate-Agnostic Search Over Vector Embeddings and Structured Data](https://openalex.org/W4399174383)**

> ACORN introduces the idea of predicate subgraph traversal to emulate a theoretically ideal, but impractical, hybrid search strategy.

**22. [ACORN: Performant and Predicate-Agnostic Search Over Vector Embeddings and Structured Data](https://openalex.org/W4399174383)**

> ACORN's predicate-agnostic construction algorithm is designed to enable this effective search strategy, while supporting a wide array of predicate sets and query semantics.

**23. [GGNN: Graph-Based GPU Nearest Neighbor Search](https://openalex.org/W2992678377)**

> Since PQT (Wiescholleket al., 2016), FAISS (Johnsonet al., 2021), and SONG (Zhaoet al., 2020) started to leverage the massive parallelism offered by GPUs, GPU-based implementations are a crucial resource for today’s state-of-the-art ANN methods.

**24. [GGNN: Graph-Based GPU Nearest Neighbor Search](https://openalex.org/W2992678377)**

> While most of these methods allow for faster queries, less emphasis is devoted to accelerating the construction of the underlying index structures.

**25. [Explaining the Success of Nearest Neighbor Methods in Prediction](https://openalex.org/W4301265533)**

> This monograph aims to explain the success of these methods, both in theory, for which we cover foundational nonasymptotic statistical guarantees on nearest-neighbor-based regression and classification, and in practice, for which we gather prominent methods for approximate nearest neighbor search that have been essential to scaling prediction systems reliant on nearest neighbor analysis to handle massive datasets.

**26. [Explaining the Success of Nearest Neighbor Methods in Prediction](https://openalex.org/W4301265533)**

> In these case studies, clustering structure, which is easier to verify in data and more readily interpretable by practitioners, enables successful prediction.

**27. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> Recent advances in graph-based indices have made it possible to index and search billion-point datasets with high recall and millisecond-level latency on a single commodity machine with an SSD.

**28. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> To overcome this drawback, the current industry practice for manifesting updates into such indices is to periodically re-build these indices, which can be prohibitively expensive.
