# Which index structures speed up similarity search, and what happens to recall and memory?

## Findings

“It enables the construction of a high accuracyk-NN graph on 95 million images from the Yfcc100M dataset in 35 minutes, and of a graph connecting 1 billion vectors in less than 12 hours on 4 Maxwell Titan X GPUs.” [W2593864460](https://openalex.org/W2593864460)

“Our method is designed to take advantage of GPU architectures to accelerate the hierarchical construction of the index structure and for performing the query.” [W2992678377](https://openalex.org/W2992678377)

“We present SeqOthello, an ultra-fast and memory-efficient indexing structure to support arbitrary sequence query against large collections of RNA-seq experiments.” [W2788348538](https://openalex.org/W2788348538)

“It takes SeqOthello only 5 min and 19.1 GB memory to conduct a global survey of 11,658 fusion events against 10,113 TCGA Pan-Cancer RNA-seq datasets.” [W2788348538](https://openalex.org/W2788348538)

## Research directions

Compare SeqOthello with pre-screening compounds, measuring conduct a global survey of 11,658 fusion events against 10,113 TCGA Pan-Cancer RNA-seq datasets. [W4240082606](https://openalex.org/W4240082606)

Compare SpaceLight with existing methods, measuring topological fingerprint similarity searching in large, practically non-enumerable combinatorial fragment spaces. [W3093697811](https://openalex.org/W3093697811)

## Open questions

- What is the impact of pre-screening compounds on the efficiency of RNA-seq similarity searches?
- How does SpaceLight's approach to topological fingerprint similarity searching compare to existing methods in terms of computational efficiency and accuracy?

## Source excerpts

**1. [Billion-Scale Similarity Search with GPUs](https://openalex.org/W2593864460)**

> We propose a novel design fork-selection.

**2. [Billion-Scale Similarity Search with GPUs](https://openalex.org/W2593864460)**

> It enables the construction of a high accuracyk-NN graph on 95 million images from the Yfcc100M dataset in 35 minutes, and of a graph connecting 1 billion vectors in less than 12 hours on 4 Maxwell Titan X GPUs.

**3. [GGNN: Graph-Based GPU Nearest Neighbor Search](https://openalex.org/W2992678377)**

> Since PQT (Wiescholleket al., 2016), FAISS (Johnsonet al., 2021), and SONG (Zhaoet al., 2020) started to leverage the massive parallelism offered by GPUs, GPU-based implementations are a crucial resource for today’s state-of-the-art ANN methods.

**4. [GGNN: Graph-Based GPU Nearest Neighbor Search](https://openalex.org/W2992678377)**

> Our method is designed to take advantage of GPU architectures to accelerate the hierarchical construction of the index structure and for performing the query.

**5. [SeqOthello: querying RNA-seq experiments at scale](https://openalex.org/W2788348538)**

> We present SeqOthello, an ultra-fast and memory-efficient indexing structure to support arbitrary sequence query against large collections of RNA-seq experiments.

**6. [SeqOthello: querying RNA-seq experiments at scale](https://openalex.org/W2788348538)**

> It takes SeqOthello only 5 min and 19.1 GB memory to conduct a global survey of 11,658 fusion events against 10,113 TCGA Pan-Cancer RNA-seq datasets.

**7. [Chemical Structure Similarity Search for Ligand-based Virtual Screening: Methods and Computational Resources](https://openalex.org/W2277007946)**

> The latter can be accelerated by pre-screening compounds and omitting those that miss one (or more) specified fragments from the query.

**8. [Chemical Structure Similarity Search for Ligand-based Virtual Screening: Methods and Computational Resources](https://openalex.org/W2277007946)**

> This makes 3-D similarity search algorithms time-consuming, and in general requires high performance computing (HPC) resources.

**9. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> It was found that activity-relevant similarity values can be identified as a characteristic feature of fingerprints.

**10. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> In addition, the analysis presented herein helped to rationalize differences in fingerprint search performance.

**11. [Meta-Path Guided Embedding for Similarity Search in Large-Scale Heterogeneous Information Networks](https://openalex.org/W2546547051)**

> In this paper, we re-examine similarity search in HINs and propose a novel embedding-based framework.

**12. [Meta-Path Guided Embedding for Similarity Search in Large-Scale Heterogeneous Information Networks](https://openalex.org/W2546547051)**

> Moreover, an efficient and parallel sampling-based optimization algorithm has been developed to learn embeddings in large-scale HINs.

**13. [Topological Similarity Search in Large Combinatorial Fragment Spaces](https://openalex.org/W3093697811)**

> In this work, we present a novel search algorithm named SpaceLight for topological fingerprint similarity searching in large, practically non-enumerable combinatorial fragment spaces.

**14. [Topological Similarity Search in Large Combinatorial Fragment Spaces](https://openalex.org/W3093697811)**

> In contrast to existing methods, SpaceLight is able to utilize the combinatorial character of these chemical spaces for efficiency while maintaining a high correlation of the description of molecular similarity to well-known molecular fingerprints like ECFP.
