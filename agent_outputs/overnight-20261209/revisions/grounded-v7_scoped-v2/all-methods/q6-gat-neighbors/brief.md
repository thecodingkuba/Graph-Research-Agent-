# How do approximate nearest-neighbor indexes trade search accuracy for query time in high-dimensional embeddings?

## Findings

“RaBitQ guarantees a sharp theoretical error bound and provides good empirical accuracy at the same time.” [W4399175194](https://openalex.org/W4399175194)

“Some early graph-based approaches have shown attractive theoretical guarantees on search time complexity, but they all suffer from the problem of high indexing time complexity.” [W2963284996](https://openalex.org/W2963284996)

## Research directions

Compare MRNG with existing graph-based approaches, measuring very low search complexity (close to logarithmic time). [W2963284996](https://openalex.org/W2963284996)

Compare segment graph with single ANNS index, measuring losslessly compresses n ANNS indexes, reducing indexing cost by a factor of Ω(n). [W4393183654](https://openalex.org/W4393183654)

## Open questions

- What is the impact of the segment graph on the indexing cost when n is large?
- How does the logarithmic time complexity of MRNG compare to the indexing time of existing graph-based approaches?

## Source excerpts

**1. [RaBitQ: Quantizing High-Dimensional Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search](https://openalex.org/W4399175194)**

> RaBitQ guarantees a sharp theoretical error bound and provides good empirical accuracy at the same time.

**2. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> Among them, navigating spreading-out graph (NSG) provides fine theoretical analysis and achieves state-of-the-art performance.

**3. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> However, we find there are several limitations with NSG: 1) NSG has no theoretical guarantee on nearest neighbor search when the query is not indexed in the database; and 2) NSG is too sparse which harms the search performance.

**4. [Approximate Nearest Neighbor Search on High Dimensional Data — Experiments, Analyses, and Improvement](https://openalex.org/W2963265099)**

> Because exact searching results are not efficient for a high-dimensional space, a lot of efforts have turned to approximate nearest neighbor search.

**5. [Approximate Nearest Neighbor Search on High Dimensional Data — Experiments, Analyses, and Improvement](https://openalex.org/W2963265099)**

> Our study (1) is cross-disciplinary (i.e., including 19 algorithms in different domains, and from practitioners) and (2) has evaluated a diverse range of settings, including 20 datasets, several evaluation metrics, and different query workloads.

**6. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> Some early graph-based approaches have shown attractive theoretical guarantees on search time complexity, but they all suffer from the problem of high indexing time complexity.

**7. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> Then, we propose a novel graph structure called Monotonic Relative Neighborhood Graph (MRNG) which guarantees very low search complexity (close to logarithmic time).

**8. [SeRF: Segment Graph for Range-Filtering Approximate Nearest Neighbor Search](https://openalex.org/W4393183654)**

> To overcome these challenges, for the query range contains all attribute values smaller than a user-provided threshold, we design a structure called the segment graph whose index time and size are the same as a single ANNS index, yet can losslessly compress the n ANNS indexes, reducing the indexing cost by a factor of Ω(n).

**9. [GGNN: Graph-Based GPU Nearest Neighbor Search](https://openalex.org/W2992678377)**

> Since PQT (Wiescholleket al., 2016), FAISS (Johnsonet al., 2021), and SONG (Zhaoet al., 2020) started to leverage the massive parallelism offered by GPUs, GPU-based implementations are a crucial resource for today’s state-of-the-art ANN methods.

**10. [GGNN: Graph-Based GPU Nearest Neighbor Search](https://openalex.org/W2992678377)**

> Our method is designed to take advantage of GPU architectures to accelerate the hierarchical construction of the index structure and for performing the query.
