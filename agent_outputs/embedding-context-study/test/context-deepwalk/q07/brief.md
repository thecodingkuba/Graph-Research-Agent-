# Which index structures speed up similarity search, and what happens to recall and memory?

## Findings

“In this paper, we present the first graph-based ANNS index that reflects corpus updates into the index in real-time without compromising on search performance.” [W3160873191](https://openalex.org/W3160873191)

“This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.” [W3160873191](https://openalex.org/W3160873191)

“On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.” [W4390647563](https://openalex.org/W4390647563)

“Further, NSSG is proposed to reduce the indexing complexity of the SSG for large-scale applications.” [W3136183693](https://openalex.org/W3136183693)

“It enables the construction of a high accuracyk-NN graph on 95 million images from the Yfcc100M dataset in 35 minutes, and of a graph connecting 1 billion vectors in less than 12 hours on 4 Maxwell Titan X GPUs.” [W2593864460](https://openalex.org/W2593864460)

## Research directions

Compare pre-screening compounds with full screening, measuring acceleration of 3-D similarity search algorithms and reduction in computational resources usage. [W2277007946](https://openalex.org/W2277007946)

Compare high performance computing (HPC) resources with standard computing resources, measuring improved performance of 3-D similarity search algorithms. [W2277007946](https://openalex.org/W2277007946)

## Open questions

- What is the impact of pre-screening compounds on the recall rate in 3-D similarity search algorithms?
- How does the use of high performance computing (HPC) resources affect the time complexity of 3-D similarity search algorithms?

## Source excerpts

**1. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> In this paper, we present the first graph-based ANNS index that reflects corpus updates into the index in real-time without compromising on search performance.

**2. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.

**3. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> In this paper, we present Starling, an I/O-efficient disk-resident graph index framework that optimizes data layout and search strategy within the segment.

**4. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.

**5. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> SSGs define a new family of MSNETs in which the out-edges of each node are distributed evenly in all directions.

**6. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> Further, NSSG is proposed to reduce the indexing complexity of the SSG for large-scale applications.

**7. [Billion-Scale Similarity Search with GPUs](https://openalex.org/W2593864460)**

> We propose a novel design fork-selection.

**8. [Billion-Scale Similarity Search with GPUs](https://openalex.org/W2593864460)**

> It enables the construction of a high accuracyk-NN graph on 95 million images from the Yfcc100M dataset in 35 minutes, and of a graph connecting 1 billion vectors in less than 12 hours on 4 Maxwell Titan X GPUs.

**9. [Chemical Structure Similarity Search for Ligand-based Virtual Screening: Methods and Computational Resources](https://openalex.org/W2277007946)**

> The latter can be accelerated by pre-screening compounds and omitting those that miss one (or more) specified fragments from the query.

**10. [Chemical Structure Similarity Search for Ligand-based Virtual Screening: Methods and Computational Resources](https://openalex.org/W2277007946)**

> This makes 3-D similarity search algorithms time-consuming, and in general requires high performance computing (HPC) resources.

**11. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> It was found that activity-relevant similarity values can be identified as a characteristic feature of fingerprints.

**12. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> In addition, the analysis presented herein helped to rationalize differences in fingerprint search performance.

**13. [Meta-Path Guided Embedding for Similarity Search in Large-Scale Heterogeneous Information Networks](https://openalex.org/W2546547051)**

> In this paper, we re-examine similarity search in HINs and propose a novel embedding-based framework.

**14. [Meta-Path Guided Embedding for Similarity Search in Large-Scale Heterogeneous Information Networks](https://openalex.org/W2546547051)**

> Moreover, an efficient and parallel sampling-based optimization algorithm has been developed to learn embeddings in large-scale HINs.

**15. [Robust and Flexible Discrete Hashing for Cross-Modal Similarity Search](https://openalex.org/W2733636222)**

> We argue that there are some limitations that need to be further considered for unsupervised multimodal hashing: 1) most existing methods drop the discrete constraints to simplify the optimization, which will cause large quantization error; 2) many methods are sensitive to outliers and noises since they use ℓ2-norm in their objective functions which can amplify the errors; and 3) the weight of each modality, which greatly influences the retrieval performance, is manually or empirically determined and may not fully fit the specific training set.

**16. [Robust and Flexible Discrete Hashing for Cross-Modal Similarity Search](https://openalex.org/W2733636222)**

> The above limitations may significantly degrade the retrieval accuracy of unsupervised multimodal hashing methods.
