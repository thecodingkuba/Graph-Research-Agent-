# Which index structures speed up similarity search, and what happens to recall and memory?

## Findings

“In this paper, we present the first graph-based ANNS index that reflects corpus updates into the index in real-time without compromising on search performance.” [W3160873191](https://openalex.org/W3160873191)

“On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.” [W4390647563](https://openalex.org/W4390647563)

“It enables the construction of a high accuracyk-NN graph on 95 million images from the Yfcc100M dataset in 35 minutes, and of a graph connecting 1 billion vectors in less than 12 hours on 4 Maxwell Titan X GPUs.” [W2593864460](https://openalex.org/W2593864460)

## Research directions

Compare Starling with SSG, measuring performance and scalability of high-dimensional vector similarity search. [W2277007946](https://openalex.org/W2277007946) [W4240082606](https://openalex.org/W4240082606)

Compare NSG with existing methods, measuring performance in E-commercial scenario. [W4240082606](https://openalex.org/W4240082606) [W4387969474](https://openalex.org/W4387969474)

## Open questions

- What is the impact of low-dimensionality positional embeddings on the accuracy of homology detection?
- How does the navigating spreading-out graph (NSG) compare to existing methods in terms of memory usage?

## Source excerpts

**1. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> In this paper, we present the first graph-based ANNS index that reflects corpus updates into the index in real-time without compromising on search performance.

**2. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.

**3. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> SSGs define a new family of MSNETs in which the out-edges of each node are distributed evenly in all directions.

**4. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> Further, NSSG is proposed to reduce the indexing complexity of the SSG for large-scale applications.

**5. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> In this paper, we present Starling, an I/O-efficient disk-resident graph index framework that optimizes data layout and search strategy within the segment.

**6. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.

**7. [Billion-Scale Similarity Search with GPUs](https://openalex.org/W2593864460)**

> We propose a novel design fork-selection.

**8. [Billion-Scale Similarity Search with GPUs](https://openalex.org/W2593864460)**

> It enables the construction of a high accuracyk-NN graph on 95 million images from the Yfcc100M dataset in 35 minutes, and of a graph connecting 1 billion vectors in less than 12 hours on 4 Maxwell Titan X GPUs.

**9. [Chemical Structure Similarity Search for Ligand-based Virtual Screening: Methods and Computational Resources](https://openalex.org/W2277007946)**

> This makes 3-D similarity search algorithms time-consuming, and in general requires high performance computing (HPC) resources.

**10. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> However, it was also shown that such values cannot be reliably used as thresholds for practical similarity search calculations.

**11. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> It was found that activity-relevant similarity values can be identified as a characteristic feature of fingerprints.

**12. [Sensitive remote homology search by local alignment of small positional embeddings from protein language models](https://openalex.org/W4387969474)**

> Search methods based on primary sequence struggle to accurately detect homology between sequences with less than 20% amino acid identity.

**13. [Sensitive remote homology search by local alignment of small positional embeddings from protein language models](https://openalex.org/W4387969474)**

> In this work, we show that low-dimensionality positional embeddings can be used directly in speed-optimized local search algorithms.

**14. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> In addition, NSG shows superior performance in the E-commercial scenario of Taobao (Alibaba Group) and has been integrated into their billion-scale search engine.

**15. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> The NSG takes the four aspects into account simultaneously.
