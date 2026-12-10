# Which index structures speed up similarity search, and what happens to recall and memory?

## Findings

“In this paper, we present the first graph-based ANNS index that reflects corpus updates into the index in real-time without compromising on search performance.” [W3160873191](https://openalex.org/W3160873191)

“This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.” [W3160873191](https://openalex.org/W3160873191)

“On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.” [W4390647563](https://openalex.org/W4390647563)

“This makes 3-D similarity search algorithms time-consuming, and in general requires high performance computing (HPC) resources.” [W2277007946](https://openalex.org/W2277007946)

“The FASTA programs provide a comprehensive set of rapid similarity searching tools (fasta36, fastx36, tfastx36, fasty36, tfasty36), similar to those provided by the BLAST package, as well as programs for slower, optimal, local, and global similarity searches (ssearch36, ggsearch36), and for searching with short peptides and oligonucleotides (fasts36, fastm36).” [W4293430819](https://openalex.org/W4293430819)

## Research directions

Compare implementing a novel design fork-selection with existing methods, measuring a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods. [W3160873191](https://openalex.org/W3160873191)

Compare implementing Starling with existing methods, measuring up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 milli-. [W4390647563](https://openalex.org/W4390647563)

## Open questions

- What is the impact of the novel design fork-selection on the cost of maintaining freshness in indices compared to existing methods?
- How does the implementation of Starling affect the scalability and efficiency of high-dimensional vector similarity search on data segments?

## Source excerpts

**1. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> In this paper, we present the first graph-based ANNS index that reflects corpus updates into the index in real-time without compromising on search performance.

**2. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.

**3. [Billion-Scale Similarity Search with GPUs](https://openalex.org/W2593864460)**

> We propose a novel design fork-selection.

**4. [Billion-Scale Similarity Search with GPUs](https://openalex.org/W2593864460)**

> It enables the construction of a high accuracyk-NN graph on 95 million images from the Yfcc100M dataset in 35 minutes, and of a graph connecting 1 billion vectors in less than 12 hours on 4 Maxwell Titan X GPUs.

**5. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> SSGs define a new family of MSNETs in which the out-edges of each node are distributed evenly in all directions.

**6. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> Further, NSSG is proposed to reduce the indexing complexity of the SSG for large-scale applications.

**7. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> In this paper, we present Starling, an I/O-efficient disk-resident graph index framework that optimizes data layout and search strategy within the segment.

**8. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.

**9. [Topological Similarity Search in Large Combinatorial Fragment Spaces](https://openalex.org/W3093697811)**

> In this work, we present a novel search algorithm named SpaceLight for topological fingerprint similarity searching in large, practically non-enumerable combinatorial fragment spaces.

**10. [Topological Similarity Search in Large Combinatorial Fragment Spaces](https://openalex.org/W3093697811)**

> In contrast to existing methods, SpaceLight is able to utilize the combinatorial character of these chemical spaces for efficiency while maintaining a high correlation of the description of molecular similarity to well-known molecular fingerprints like ECFP.

**11. [Chemical Structure Similarity Search for Ligand-based Virtual Screening: Methods and Computational Resources](https://openalex.org/W2277007946)**

> This makes 3-D similarity search algorithms time-consuming, and in general requires high performance computing (HPC) resources.

**12. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> It was found that activity-relevant similarity values can be identified as a characteristic feature of fingerprints.

**13. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> In addition, the analysis presented herein helped to rationalize differences in fingerprint search performance.

**14. [Finding Protein and Nucleotide Similarities with FASTA](https://openalex.org/W4293430819)**

> The FASTA programs provide a comprehensive set of rapid similarity searching tools (fasta36, fastx36, tfastx36, fasty36, tfasty36), similar to those provided by the BLAST package, as well as programs for slower, optimal, local, and global similarity searches (ssearch36, ggsearch36), and for searching with short peptides and oligonucleotides (fasts36, fastm36).

**15. [Finding Protein and Nucleotide Similarities with FASTA](https://openalex.org/W4293430819)**

> The FASTA programs can produce "BLAST-like" alignment and tabular output, for ease of integration into existing analysis pipelines, and can search small, representative databases, and then report results for a larger set of sequences, using links from the smaller dataset.
