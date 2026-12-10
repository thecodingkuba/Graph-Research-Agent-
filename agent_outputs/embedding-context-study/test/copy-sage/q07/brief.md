# Which index structures speed up similarity search, and what happens to recall and memory?

## Findings

“On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.” [W4390647563](https://openalex.org/W4390647563)

“In this paper, we present Starling, an I/O-efficient disk-resident graph index framework that optimizes data layout and search strategy within the segment.” [W4390647563](https://openalex.org/W4390647563)

## Research directions

Compare SSG with NSSG, measuring recall rate and indexing complexity reduction. [W3136183693](https://openalex.org/W3136183693)

## Open questions

- What is the impact of using activity-relevant similarity values in fingerprint search algorithms?
- How does the scaffold diversity in the initial training data affect the performance of similarity searching and random selection methods?

## Source excerpts

**1. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> In this paper, we present Starling, an I/O-efficient disk-resident graph index framework that optimizes data layout and search strategy within the segment.

**2. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.

**3. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> In this paper, we present the first graph-based ANNS index that reflects corpus updates into the index in real-time without compromising on search performance.

**4. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.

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

**13. [Discovering Highly Potent Molecules from an Initial Set of Inactives Using Iterative Screening](https://openalex.org/W2888526648)**

> We show that linear and ridge regression often outperform RF and similarity searching, reducing the number of iterations to find an active compound by a factor of 2 or more.

**14. [Discovering Highly Potent Molecules from an Initial Set of Inactives Using Iterative Screening](https://openalex.org/W2888526648)**

> In addition, examination of the scaffold diversity in the data sets used shows that in some cases similarity searching and RF require two times as many iterations as random selection depending on the chemical space covered in the initial training data.
