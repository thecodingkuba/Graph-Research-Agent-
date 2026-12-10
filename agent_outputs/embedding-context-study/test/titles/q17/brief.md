# Which assumptions distinguish likelihood and distance methods for phylogenetic tree reconstruction?

## Findings

“Current paradigms for phylogenetic tree reconstruction rely on performing costly likelihood optimizations.” [W3148521828](https://openalex.org/W3148521828)

“With the aim of making tree inference feasible for problems involving more than a handful of sequences, inference under the maximum-likelihood paradigm integrates heuristic approaches to evaluate only a subset of all potential trees.” [W3148521828](https://openalex.org/W3148521828)

“The reliability of a phylogenetic inference method from genomic sequence data is ensured by its statistical consistency.” [W1786054391](https://openalex.org/W1786054391)

“Particularly, that the summary tree minimising the square distance to the trees from the sample might be different for different parameterisations.” [W1786054391](https://openalex.org/W1786054391)

“Here, focusing on full-genome data in placental mammals, we empirically test two assumptions underlying current usage of tree-building methods that account for ILS.” [W2510811827](https://openalex.org/W2510811827)

## Research directions

Compare RAxML with summary tree minimising the square distance, measuring statistical consistency of phylogenetic inference method. [W2211601939](https://openalex.org/W2211601939) [W1782752371](https://openalex.org/W1782752371)

Compare quartet distance with Robinson-Foulds tree spaces, measuring accuracy of phylogenetic similarities depiction. [W4200051093](https://openalex.org/W4200051093)

## Open questions

- What specific assumptions about incomplete lineage sorting are tested in the study by W2510811827?
- How do the tree spaces derived from information-theoretic tree distances and the quartet distance differ in their ability to group trees according to phylogenetic similarity?

## Source excerpts

**1. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> Current paradigms for phylogenetic tree reconstruction rely on performing costly likelihood optimizations.

**2. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> With the aim of making tree inference feasible for problems involving more than a handful of sequences, inference under the maximum-likelihood paradigm integrates heuristic approaches to evaluate only a subset of all potential trees.

**3. [A Metric on Phylogenetic Tree Shapes](https://openalex.org/W2763425794)**

> The metric distinguishes trees from random models known to produce different tree shapes.

**4. [A Metric on Phylogenetic Tree Shapes](https://openalex.org/W2763425794)**

> It separates trees derived from tropical versus USA influenza A sequences, which reflect the differing epidemiology of tropical and seasonal flu.

**5. [Robust Analysis of Phylogenetic Tree Space](https://openalex.org/W4200051093)**

> I find that phylogenetic similarities between cladograms are most accurately depicted in tree spaces derived from information-theoretic tree distances or the quartet distance.

**6. [Robust Analysis of Phylogenetic Tree Space](https://openalex.org/W4200051093)**

> Robinson-Foulds tree spaces exhibit prominent distortions and often fail to group trees according to phylogenetic similarity, whereas the strong influence of tree shape on the Kendall-Colijn distance makes its tree space unsuitable for many purposes.

**7. [The space of ultrametric phylogenetic trees](https://openalex.org/W1786054391)**

> The reliability of a phylogenetic inference method from genomic sequence data is ensured by its statistical consistency.

**8. [The space of ultrametric phylogenetic trees](https://openalex.org/W1786054391)**

> Particularly, that the summary tree minimising the square distance to the trees from the sample might be different for different parameterisations.

**9. [Incomplete Lineage Sorting in Mammalian Phylogenomics](https://openalex.org/W2510811827)**

> Here, focusing on full-genome data in placental mammals, we empirically test two assumptions underlying current usage of tree-building methods that account for ILS.

**10. [Epidemic Reconstruction in a Phylogenetics Framework: Transmission Trees as Partitions of the Node Set](https://openalex.org/W2211601939)**

> The use of genetic data to reconstruct the transmission tree of infectious disease epidemics and outbreaks has been the subject of an increasing number of studies, but previous approaches have usually either made assumptions that are not fully compatible with phylogenetic inference, or, where they have based inference on a phylogeny, have employed a procedure that requires this tree to be fixed.

**11. [Epidemic Reconstruction in a Phylogenetics Framework: Transmission Trees as Partitions of the Node Set](https://openalex.org/W2211601939)**

> At the same time, the coalescent-based models of the pathogen population that are employed in the methods usually used for time-resolved phylogeny reconstruction are a considerable simplification of epidemic process, as they assume that pathogen lineages mix freely.

**12. [Using RAxML to Infer Phylogenies](https://openalex.org/W1782752371)**

> Inference of phylogenetic trees under the maximum likelihood (ML) criterion represents a routine task in biological data analysis.

**13. [Using RAxML to Infer Phylogenies](https://openalex.org/W1782752371)**

> In this unit we describe how to plan analyses and use Randomized Accelerated Maximum Likelihood (RAxML) for phylogenetic inferences under ML, how to infer support values using the standard bootstrap procedure as well as other statistical measures, and how to conduct post-analyses on collections/sets of phylogenetic trees including statistical significance tests and consensus tree methods.
