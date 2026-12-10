# Which index structures speed up similarity search, and what happens to recall and memory?

## Findings

“Hierarchical NSW incrementally builds a multi-layer structure consisting of a hierarchical set of proximity graphs (layers) for nested subsets of the stored elements.” [W2963469388](https://openalex.org/W2963469388)

“Starting the search from the upper layer together with utilizing the scale separation boosts the performance compared to NSW and allows a logarithmic complexity scaling.” [W2963469388](https://openalex.org/W2963469388)

“The NSG takes the four aspects into account simultaneously.” [W2963284996](https://openalex.org/W2963284996)

“This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.” [W3160873191](https://openalex.org/W3160873191)

“On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.” [W4390647563](https://openalex.org/W4390647563)

## Research directions

Compare Hierarchical Navigable Small World Graphs (NSW) with NSG, measuring Performance boost and logarithmic complexity scaling. [W2963469388](https://openalex.org/W2963469388)

Compare Navigating Spreading-Out Graph (NSG) with Existing methods, measuring 5-10x reduction in the cost of maintaining freshness. [W2963284996](https://openalex.org/W2963284996) [W4390647563](https://openalex.org/W4390647563)

## Open questions

- What is the theoretical guarantee on nearest neighbor search for NSG when the query is not indexed in the database?
- How does the sparsity of NSG affect its search performance?

## Source excerpts

**1. [Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs](https://openalex.org/W2963469388)**

> Hierarchical NSW incrementally builds a multi-layer structure consisting of a hierarchical set of proximity graphs (layers) for nested subsets of the stored elements.

**2. [Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs](https://openalex.org/W2963469388)**

> Starting the search from the upper layer together with utilizing the scale separation boosts the performance compared to NSW and allows a logarithmic complexity scaling.

**3. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> It was found that activity-relevant similarity values can be identified as a characteristic feature of fingerprints.

**4. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> In addition, the analysis presented herein helped to rationalize differences in fingerprint search performance.

**5. [Fast approximate nearest neighbor search with the navigating spreading-out graph](https://openalex.org/W2963284996)**

> The NSG takes the four aspects into account simultaneously.

**6. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> index of sentences in documents, email, or a news index).

**7. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.

**8. [Chemical Structure Similarity Search for Ligand-based Virtual Screening: Methods and Computational Resources](https://openalex.org/W2277007946)**

> This review will summarize recent progress in the techniques for HPC-supported two and three-dimensional chemical structure similarity search algorithms, and their applications in ligand-based virtual screening.

**9. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> It has two primary components: (1) a data layout incorporating an in-memory navigation graph and a reordered disk-based graph with enhanced locality, reducing the search path length and minimizing disk bandwidth wastage; and (2) a block search strategy designed to minimize costly disk I/O operations during vector query execution.

**10. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.

**11. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> Among them, navigating spreading-out graph (NSG) provides fine theoretical analysis and achieves state-of-the-art performance.

**12. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> However, we find there are several limitations with NSG: 1) NSG has no theoretical guarantee on nearest neighbor search when the query is not indexed in the database; and 2) NSG is too sparse which harms the search performance.
