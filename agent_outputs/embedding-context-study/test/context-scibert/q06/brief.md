# How do approximate nearest-neighbor indexes trade search accuracy for query time in high-dimensional embeddings?

## Findings

“RaBitQ guarantees a sharp theoretical error bound and provides good empirical accuracy at the same time.” [W4399175194](https://openalex.org/W4399175194)

“Extensive experiments on real-world datasets confirm that (1) our method outperforms PQ and its variants in terms of accuracy-efficiency trade-off by a clear margin and (2) its empirical performance is well-aligned with our theoretical analysis.” [W4399175194](https://openalex.org/W4399175194)

“The LSH-based methods can be costly to reach high query quality due to the hash-boundary issues, while the graph-based methods can achieve better query performance by greedy expansion in an approximate proximity graph (APG).” [W4381610063](https://openalex.org/W4381610063)

“A high-quality entry point selection technique and an LSH-based pruning condition are developed to accelerate index construction and query processing by reducing the number of points to be accessed during the search.” [W4381610063](https://openalex.org/W4381610063)

“In the past decade, graph-based ANNS algorithms have been the leading paradigm in this domain, with dozens of graph-based ANNS algorithms proposed.” [W3128793550](https://openalex.org/W3128793550)

## Research directions

Compare EFANNA with exact searching, measuring query efficiency and recall. [W2526367648](https://openalex.org/W2526367648) [W2963265099](https://openalex.org/W2963265099)

Compare SeRF with single ANNS index, measuring index time and size. [W4393183654](https://openalex.org/W4393183654)

## Open questions

- What is the impact of the number of query ranges on the query performance of SeRF?
- How does the satellite system graph (SSG) improve the efficiency and scalability of approximate nearest neighbor search in high-dimensional spaces?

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

**12. [A comprehensive survey and experimental comparison of graph-based approximate nearest neighbor search](https://openalex.org/W3128793550)**

> Approximate nearest neighbor search (ANNS) constitutes an important operation in a multitude of applications, including recommendation systems, information retrieval, and pattern recognition.

**13. [A comprehensive survey and experimental comparison of graph-based approximate nearest neighbor search](https://openalex.org/W3128793550)**

> In the past decade, graph-based ANNS algorithms have been the leading paradigm in this domain, with dozens of graph-based ANNS algorithms proposed.

**14. [SeRF: Segment Graph for Range-Filtering Approximate Nearest Neighbor Search](https://openalex.org/W4393183654)**

> The query performance can be optimized by a solution that builds an ANNS index for every possible query range; however, the index time and index size become prohibitive -- the number of query ranges is quadratic to the number n of data vectors.

**15. [SeRF: Segment Graph for Range-Filtering Approximate Nearest Neighbor Search](https://openalex.org/W4393183654)**

> To overcome these challenges, for the query range contains all attribute values smaller than a user-provided threshold, we design a structure called the segment graph whose index time and size are the same as a single ANNS index, yet can losslessly compress the n ANNS indexes, reducing the indexing cost by a factor of Ω(n).

**16. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> To address above problems, we propose the satellite system graphs (SSG) and a practical variant NSSG.

**17. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> Each node in the graph builds effective connections to its neighborhood omnidirectionally, whereupon we derive SSG's excellent theoretical properties for both indexed and unindexed queries.

**18. [Explaining the Success of Nearest Neighbor Methods in Prediction](https://openalex.org/W4301265533)**

> In such settings in which we assume very little structure, what enables successful prediction is smoothness in the function being estimated for regression, and a low probability of landing near the decision boundary for classification.

**19. [Explaining the Success of Nearest Neighbor Methods in Prediction](https://openalex.org/W4301265533)**

> In these case studies, clustering structure, which is easier to verify in data and more readily interpretable by practitioners, enables successful prediction.

**20. [A Survey on Locality Sensitive Hashing Algorithms and their Applications](https://openalex.org/W3131198547)**

> Locality Sensitive Hashing (LSH) is one of the most popular techniques for finding approximate nearest neighbor searches in high-dimensional spaces.

**21. [A Survey on Locality Sensitive Hashing Algorithms and their Applications](https://openalex.org/W3131198547)**

> The main benefits of LSH are its sub-linear query performance and theoretical guarantees on the query accuracy.

**22. [GGNN: Graph-Based GPU Nearest Neighbor Search](https://openalex.org/W2992678377)**

> While most of these methods allow for faster queries, less emphasis is devoted to accelerating the construction of the underlying index structures.

**23. [Neighborhood Discriminant Hashing for Large-Scale Image Retrieval](https://openalex.org/W1997107867)**

> In this paper, we propose a novel hashing method named neighborhood discriminant hashing (NDH) (for short) to implement approximate similarity search.

**24. [Neighborhood Discriminant Hashing for Large-Scale Image Retrieval](https://openalex.org/W1997107867)**

> Different from the previous work, we propose to learn a discriminant hashing function by exploiting local discriminative information, i.e., the labels of a sample can be inherited from the neighbor samples it selects.
