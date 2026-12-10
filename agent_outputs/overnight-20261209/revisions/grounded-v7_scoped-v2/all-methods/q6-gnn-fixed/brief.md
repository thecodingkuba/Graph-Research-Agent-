# How do approximate nearest-neighbor indexes trade search accuracy for query time in high-dimensional embeddings?

## Findings

“Such algorithms aim to provide effective, efficient solutions for retrieving the nearest neighbors for a given query.” [W3128793550](https://openalex.org/W3128793550)

“The LSH-based methods can be costly to reach high query quality due to the hash-boundary issues, while the graph-based methods can achieve better query performance by greedy expansion in an approximate proximity graph (APG).” [W4381610063](https://openalex.org/W4381610063)

“Locality Sensitive Hashing (LSH) is one of the most popular techniques for finding approximate nearest neighbor searches in high-dimensional spaces.” [W3131198547](https://openalex.org/W3131198547)

“However, we find there are several limitations with NSG: 1) NSG has no theoretical guarantee on nearest neighbor search when the query is not indexed in the database; and 2) NSG is too sparse which harms the search performance.” [W3136183693](https://openalex.org/W3136183693)

“Because exact searching results are not efficient for a high-dimensional space, a lot of efforts have turned to approximate nearest neighbor search.” [W2963265099](https://openalex.org/W2963265099)

## Research directions

Compare Segment Graph with Single ANNS index, measuring Reduced indexing cost by a factor of Ω(n). [W4393183654](https://openalex.org/W4393183654)

Compare Hierarchical NSW with Single ANNS index, measuring Logarithmic complexity scaling. [W2963469388](https://openalex.org/W2963469388) [W3131198547](https://openalex.org/W3131198547)

## Open questions

- What are the theoretical guarantees on the query accuracy of the segment graph method?
- How does the logarithmic complexity scaling of hierarchical NSW compare to the sub-linear query performance of LSH methods?

## Source excerpts

**1. [A comprehensive survey and experimental comparison of graph-based approximate nearest neighbor search](https://openalex.org/W3128793550)**

> Such algorithms aim to provide effective, efficient solutions for retrieving the nearest neighbors for a given query.

**2. [RaBitQ: Quantizing High-Dimensional Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search](https://openalex.org/W4399175194)**

> RaBitQ guarantees a sharp theoretical error bound and provides good empirical accuracy at the same time.

**3. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> A scalable ANNS algorithm should be both memory-efficient and fast.

**4. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> Recently, some graph-based methods have been proposed to reduce indexing complexity by approximating the traditional graphs; these methods have achieved revolutionary performance on million-scale datasets.

**5. [Query-aware locality-sensitive hashing for approximate nearest neighbor search](https://openalex.org/W2294518132)**

> In this paper, we introduce a novel concept of query-aware bucket partition which uses a given query as the "anchor" for bucket partition.

**6. [Query-aware locality-sensitive hashing for approximate nearest neighbor search](https://openalex.org/W2294518132)**

> Accordingly, a query-aware LSH function is a random projection coupled with query-aware bucket partition, which removes random shift required by traditional query-oblivious LSH functions.

**7. [Towards Efficient Index Construction and Approximate Nearest Neighbor Search in High-Dimensional Spaces](https://openalex.org/W4381610063)**

> The LSH-based methods can be costly to reach high query quality due to the hash-boundary issues, while the graph-based methods can achieve better query performance by greedy expansion in an approximate proximity graph (APG).

**8. [Towards Efficient Index Construction and Approximate Nearest Neighbor Search in High-Dimensional Spaces](https://openalex.org/W4381610063)**

> However, the construction cost of these APGs can be one or two orders of magnitude higher than that for building hash-based indexes.

**9. [GGNN: Graph-Based GPU Nearest Neighbor Search](https://openalex.org/W2992678377)**

> Since PQT (Wiescholleket al., 2016), FAISS (Johnsonet al., 2021), and SONG (Zhaoet al., 2020) started to leverage the massive parallelism offered by GPUs, GPU-based implementations are a crucial resource for today’s state-of-the-art ANN methods.

**10. [GGNN: Graph-Based GPU Nearest Neighbor Search](https://openalex.org/W2992678377)**

> Our method is designed to take advantage of GPU architectures to accelerate the hierarchical construction of the index structure and for performing the query.

**11. [Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs](https://openalex.org/W2963469388)**

> Hierarchical NSW incrementally builds a multi-layer structure consisting of a hierarchical set of proximity graphs (layers) for nested subsets of the stored elements.

**12. [Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs](https://openalex.org/W2963469388)**

> Starting the search from the upper layer together with utilizing the scale separation boosts the performance compared to NSW and allows a logarithmic complexity scaling.

**13. [A Survey on Locality Sensitive Hashing Algorithms and their Applications](https://openalex.org/W3131198547)**

> Locality Sensitive Hashing (LSH) is one of the most popular techniques for finding approximate nearest neighbor searches in high-dimensional spaces.

**14. [A Survey on Locality Sensitive Hashing Algorithms and their Applications](https://openalex.org/W3131198547)**

> The main benefits of LSH are its sub-linear query performance and theoretical guarantees on the query accuracy.

**15. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> However, we find there are several limitations with NSG: 1) NSG has no theoretical guarantee on nearest neighbor search when the query is not indexed in the database; and 2) NSG is too sparse which harms the search performance.

**16. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> Among them, navigating spreading-out graph (NSG) provides fine theoretical analysis and achieves state-of-the-art performance.

**17. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> Recent advances in graph-based indices have made it possible to index and search billion-point datasets with high recall and millisecond-level latency on a single commodity machine with an SSD.

**18. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> To overcome this drawback, the current industry practice for manifesting updates into such indices is to periodically re-build these indices, which can be prohibitively expensive.

**19. [Learning to Hash for Indexing Big Data—A Survey](https://openalex.org/W2963213486)**

> In many critical applications such as large-scale search and pattern matching, finding the nearest neighbors to a query is a fundamental research problem.

**20. [Learning to Hash for Indexing Big Data—A Survey](https://openalex.org/W2963213486)**

> In addition, we also summarize recent hashing approaches utilizing the deep learning models.

**21. [ACORN: Performant and Predicate-Agnostic Search Over Vector Embeddings and Structured Data](https://openalex.org/W4399174383)**

> To address this, we present ACORN, an approach for performant and predicate-agnostic hybrid search.

**22. [ACORN: Performant and Predicate-Agnostic Search Over Vector Embeddings and Structured Data](https://openalex.org/W4399174383)**

> ACORN introduces the idea of predicate subgraph traversal to emulate a theoretically ideal, but impractical, hybrid search strategy.

**23. [Approximate Nearest Neighbor Search on High Dimensional Data — Experiments, Analyses, and Improvement](https://openalex.org/W2963265099)**

> Because exact searching results are not efficient for a high-dimensional space, a lot of efforts have turned to approximate nearest neighbor search.

**24. [Approximate Nearest Neighbor Search on High Dimensional Data — Experiments, Analyses, and Improvement](https://openalex.org/W2963265099)**

> In this paper, we conduct a comprehensive experimental evaluation of many state-of-the-art methods for approximate nearest neighbor search.

**25. [High-Dimensional Approximate Nearest Neighbor Search: with Reliable and Efficient Distance Comparison Operations](https://openalex.org/W4381329139)**

> We observe that in high-dimensional space, the time consumption of nearly all AKNN algorithms is dominated by that of the distance comparison operations (DCOs).

**26. [High-Dimensional Approximate Nearest Neighbor Search: with Reliable and Efficient Distance Comparison Operations](https://openalex.org/W4381329139)**

> To speed it up, we propose a randomized algorithm named ADSampling which runs in logarithmic time wrt the dimensionality for the majority of DCOs and succeeds with high probability.

**27. [EFANNA : An Extremely Fast Approximate Nearest Neighbor Search Algorithm Based on kNN Graph](https://openalex.org/W2526367648)**

> These methods construct a $k$-nearest neighbor ($k$NN) graph offline.

**28. [EFANNA : An Extremely Fast Approximate Nearest Neighbor Search Algorithm Based on kNN Graph](https://openalex.org/W2526367648)**

> And at online search stage, these methods find candidate neighbors of a query point in some way (\eg, random selection), and then check the neighbors of these candidate neighbors for closer ones iteratively.

**29. [SeRF: Segment Graph for Range-Filtering Approximate Nearest Neighbor Search](https://openalex.org/W4393183654)**

> The query performance can be optimized by a solution that builds an ANNS index for every possible query range; however, the index time and index size become prohibitive -- the number of query ranges is quadratic to the number n of data vectors.

**30. [SeRF: Segment Graph for Range-Filtering Approximate Nearest Neighbor Search](https://openalex.org/W4393183654)**

> To overcome these challenges, for the query range contains all attribute values smaller than a user-provided threshold, we design a structure called the segment graph whose index time and size are the same as a single ANNS index, yet can losslessly compress the n ANNS indexes, reducing the indexing cost by a factor of Ω(n).
