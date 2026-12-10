# Which index structures speed up similarity search, and what happens to recall and memory?

## Findings

“We show that linear and ridge regression often outperform RF and similarity searching, reducing the number of iterations to find an active compound by a factor of 2 or more.” [W2888526648](https://openalex.org/W2888526648)

“In addition, examination of the scaffold diversity in the data sets used shows that in some cases similarity searching and RF require two times as many iterations as random selection depending on the chemical space covered in the initial training data.” [W2888526648](https://openalex.org/W2888526648)

“In this paper, we present the first graph-based ANNS index that reflects corpus updates into the index in real-time without compromising on search performance.” [W3160873191](https://openalex.org/W3160873191)

“This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.” [W3160873191](https://openalex.org/W3160873191)

“In this paper, we present Starling, an I/O-efficient disk-resident graph index framework that optimizes data layout and search strategy within the segment.” [W4390647563](https://openalex.org/W4390647563)

## Research directions

Compare FreshDiskANN with existing methods, measuring reduced cost of maintaining freshness in indices by 5-10x. [W3160873191](https://openalex.org/W3160873191)

Compare Starling with data segment with 2GB memory and 10GB disk capacity, measuring accommodates up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency <. [W4390647563](https://openalex.org/W4390647563)

## Open questions

- What is the impact of the ℓ2,1-norm on the robustness of the learned model in the RFDH method?
- How does the activity-relevant similarity values identified in fingerprints affect practical similarity search calculations?

## Source excerpts

**1. [Discovering Highly Potent Molecules from an Initial Set of Inactives Using Iterative Screening](https://openalex.org/W2888526648)**

> We show that linear and ridge regression often outperform RF and similarity searching, reducing the number of iterations to find an active compound by a factor of 2 or more.

**2. [Discovering Highly Potent Molecules from an Initial Set of Inactives Using Iterative Screening](https://openalex.org/W2888526648)**

> In addition, examination of the scaffold diversity in the data sets used shows that in some cases similarity searching and RF require two times as many iterations as random selection depending on the chemical space covered in the initial training data.

**3. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> In this paper, we present the first graph-based ANNS index that reflects corpus updates into the index in real-time without compromising on search performance.

**4. [FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search](https://openalex.org/W3160873191)**

> This represents a 5-10x reduction in the cost of maintaining freshness in indices when compared to existing methods.

**5. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> In this paper, we present Starling, an I/O-efficient disk-resident graph index framework that optimizes data layout and search strategy within the segment.

**6. [Starling: An I/O-Efficient Disk-Resident Graph Index Framework for High-Dimensional Vector Similarity Search on Data Segment](https://openalex.org/W4390647563)**

> On a data segment with 2GB memory and 10GB disk capacity, Starling can accommodate up to 33 million vectors in 128 dimensions, offering HVSS with over 0.9 average precision and top-10 recall rate, and latency under 1 millisecond.

**7. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> Among them, navigating spreading-out graph (NSG) provides fine theoretical analysis and achieves state-of-the-art performance.

**8. [High Dimensional Similarity Search with Satellite System Graph: Efficiency, Scalability, and Unindexed Query Compatibility](https://openalex.org/W3136183693)**

> However, we find there are several limitations with NSG: 1) NSG has no theoretical guarantee on nearest neighbor search when the query is not indexed in the database; and 2) NSG is too sparse which harms the search performance.

**9. [Meta-Path Guided Embedding for Similarity Search in Large-Scale Heterogeneous Information Networks](https://openalex.org/W2546547051)**

> In this paper, we re-examine similarity search in HINs and propose a novel embedding-based framework.

**10. [Meta-Path Guided Embedding for Similarity Search in Large-Scale Heterogeneous Information Networks](https://openalex.org/W2546547051)**

> Moreover, an efficient and parallel sampling-based optimization algorithm has been developed to learn embeddings in large-scale HINs.

**11. [Billion-Scale Similarity Search with GPUs](https://openalex.org/W2593864460)**

> We propose a novel design fork-selection.

**12. [Billion-Scale Similarity Search with GPUs](https://openalex.org/W2593864460)**

> It enables the construction of a high accuracyk-NN graph on 95 million images from the Yfcc100M dataset in 35 minutes, and of a graph connecting 1 billion vectors in less than 12 hours on 4 Maxwell Titan X GPUs.

**13. [MOST: most-similar ligand based approach to target prediction](https://openalex.org/W2593450356)**

> In a temporal validation, the Ki dataset from CHEMBL19 were used to train models and predict the bioactivity of newly deposited ligands in CHEMBL20.

**14. [Robust and Flexible Discrete Hashing for Cross-Modal Similarity Search](https://openalex.org/W2733636222)**

> In the proposed RFDH model, binary codes are directly learned based on discrete matrix decomposition, so that the large quantization error caused by relaxation is avoided.

**15. [Robust and Flexible Discrete Hashing for Cross-Modal Similarity Search](https://openalex.org/W2733636222)**

> Moreover, the ℓ2,1-norm is used in the objective function to improve the robustness, such that the learned model is not sensitive to data outliers and noises.

**16. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> However, it was also shown that such values cannot be reliably used as thresholds for practical similarity search calculations.

**17. [Activity-relevant similarity values for fingerprints and implications for similarity searching](https://openalex.org/W4240082606)**

> It was found that activity-relevant similarity values can be identified as a characteristic feature of fingerprints.
