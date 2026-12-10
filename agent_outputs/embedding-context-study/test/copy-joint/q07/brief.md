# Which index structures speed up similarity search, and what happens to recall and memory?

## Findings

“In this paper, we present the first graph-based ANNS index that reflects corpus updates into the index in real-time without compromising on search performance.” [W3160873191](https://openalex.org/W3160873191)

“This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.” [W3160873191](https://openalex.org/W3160873191)

“On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.” [W4390647563](https://openalex.org/W4390647563)

“Further, NSSG is proposed to reduce the indexing complexity of the SSG for large-scale applications.” [W3136183693](https://openalex.org/W3136183693)

“It enables the construction of a high accuracyk-NN graph on 95 million images from the Yfcc100M dataset in 35 minutes, and of a graph connecting 1 billion vectors in less than 12 hours on 4 Maxwell Titan X GPUs.” [W2593864460](https://openalex.org/W2593864460)

## Research directions

Compare pre-screening compounds with full screening, measuring acceleration of 3-D similarity search algorithms and reduction in computational resources usage. [W2277007946](https://openalex.org/W2277007946)

Compare iterative screening with random selection, measuring reduction in the number of iterations to find an active compound by a factor of 2 or more. [W2888526648](https://openalex.org/W2888526648)

## Open questions

- What is the impact of using activity-relevant similarity values on the performance of similarity searching algorithms?
- How does the FASTA program's ability to produce BLAST-like alignment and tabular output affect the integration into existing analysis pipelines?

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

**11. [Discovering Highly Potent Molecules from an Initial Set of Inactives Using Iterative Screening](https://openalex.org/W2888526648)**

> We show that linear and ridge regression often outperform RF and similarity searching, reducing the number of iterations to find an active compound by a factor of 2 or more.

**12. [Discovering Highly Potent Molecules from an Initial Set of Inactives Using Iterative Screening](https://openalex.org/W2888526648)**

> In addition, examination of the scaffold diversity in the data sets used shows that in some cases similarity searching and RF require two times as many iterations as random selection depending on the chemical space covered in the initial training data.

**13. [Topological Similarity Search in Large Combinatorial Fragment Spaces](https://openalex.org/W3093697811)**

> In this work, we present a novel search algorithm named SpaceLight for topological fingerprint similarity searching in large, practically non-enumerable combinatorial fragment spaces.

**14. [Topological Similarity Search in Large Combinatorial Fragment Spaces](https://openalex.org/W3093697811)**

> In contrast to existing methods, SpaceLight is able to utilize the combinatorial character of these chemical spaces for efficiency while maintaining a high correlation of the description of molecular similarity to well-known molecular fingerprints like ECFP.

**15. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> It was found that activity-relevant similarity values can be identified as a characteristic feature of fingerprints.

**16. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> In addition, the analysis presented herein helped to rationalize differences in fingerprint search performance.

**17. [Finding Protein and Nucleotide Similarities with FASTA](https://openalex.org/W4293430819)**

> The FASTA programs provide a comprehensive set of rapid similarity searching tools (fasta36, fastx36, tfastx36, fasty36, tfasty36), similar to those provided by the BLAST package, as well as programs for slower, optimal, local, and global similarity searches (ssearch36, ggsearch36), and for searching with short peptides and oligonucleotides (fasts36, fastm36).

**18. [Finding Protein and Nucleotide Similarities with FASTA](https://openalex.org/W4293430819)**

> The FASTA programs can produce "BLAST-like" alignment and tabular output, for ease of integration into existing analysis pipelines, and can search small, representative databases, and then report results for a larger set of sequences, using links from the smaller dataset.
