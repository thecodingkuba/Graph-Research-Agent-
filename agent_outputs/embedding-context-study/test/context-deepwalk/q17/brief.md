# Which assumptions distinguish likelihood and distance methods for phylogenetic tree reconstruction?

## Findings

“Current paradigms for phylogenetic tree reconstruction rely on performing costly likelihood optimizations.” [W3148521828](https://openalex.org/W3148521828)

“With the aim of making tree inference feasible for problems involving more than a handful of sequences, inference under the maximum-likelihood paradigm integrates heuristic approaches to evaluate only a subset of all potential trees.” [W3148521828](https://openalex.org/W3148521828)

## Research directions

Compare likelihood optimizations with heuristic approaches, measuring feasibility of tree inference for problems involving more than a handful of sequences. [W3148521828](https://openalex.org/W3148521828)

Compare metric on phylogenetic tree shapes with random models, measuring distinguishing trees from random models. [W2763425794](https://openalex.org/W2763425794)

## Open questions

- What are the specific deviations from the strict molecular clock that the new method of rooting a tree based on its branch length distribution is designed to handle?
- How does the new method of rooting a tree based on its branch length distribution compare to midpoint rerooting in accuracy, and under what conditions does it outperform midpoint rerooting?

## Source excerpts

**1. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> Current paradigms for phylogenetic tree reconstruction rely on performing costly likelihood optimizations.

**2. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> With the aim of making tree inference feasible for problems involving more than a handful of sequences, inference under the maximum-likelihood paradigm integrates heuristic approaches to evaluate only a subset of all potential trees.

**3. [A Metric on Phylogenetic Tree Shapes](https://openalex.org/W2763425794)**

> The metric distinguishes trees from random models known to produce different tree shapes.

**4. [A Metric on Phylogenetic Tree Shapes](https://openalex.org/W2763425794)**

> It separates trees derived from tropical versus USA influenza A sequences, which reflect the differing epidemiology of tropical and seasonal flu.

**5. [Minimum variance rooting of phylogenetic trees and implications for species tree reconstruction](https://openalex.org/W2743986353)**

> In this paper, we introduce a new method of rooting a tree based on its branch length distribution; our method, which minimizes the variance of root to tip distances, is inspired by the traditional midpoint rerooting and is justified when deviations from the strict molecular clock are random.

**6. [Minimum variance rooting of phylogenetic trees and implications for species tree reconstruction](https://openalex.org/W2743986353)**

> In extensive simulations that consider discordance between gene trees and the species tree, we show that the new method is more accurate than midpoint rerooting, but its relative accuracy compared to using outgroups to root gene trees depends on the size of the dataset and levels of deviations from the strict clock.

**7. [Extending the Conserved Phylogenetic Core of Archaea Disentangles the Evolution of the Third Domain of Life](https://openalex.org/W2127567371)**

> Moreover, SSU rRNA phylogenies can be heavily biased by tree reconstruction artifacts.

**8. [Incomplete Lineage Sorting in Mammalian Phylogenomics](https://openalex.org/W2510811827)**

> Here, focusing on full-genome data in placental mammals, we empirically test two assumptions underlying current usage of tree-building methods that account for ILS.

**9. [Incomplete lineage sorting and long-branch attraction confound phylogenomic inference of Pancrustacea](https://openalex.org/W4391359164)**

> Methods To investigate and resolve the root of phylogenetic ambiguity in Pancrustacea, we re-evaluated the evolutionary relationships of major pancrustacean clades using a phylogenetically informed orthology approach and assessed the effect of systematic errors, with a major focus on long branch attraction (LBA) and incomplete lineage sorting (ILS).

**10. [Incomplete lineage sorting and long-branch attraction confound phylogenomic inference of Pancrustacea](https://openalex.org/W4391359164)**

> Examination of gene trees reveals that the grouping of Multicrustacea and Xenocarida in previous phylogenetic studies may represent LBA artefacts.

**11. [Epidemic Reconstruction in a Phylogenetics Framework: Transmission Trees as Partitions of the Node Set](https://openalex.org/W2211601939)**

> The use of genetic data to reconstruct the transmission tree of infectious disease epidemics and outbreaks has been the subject of an increasing number of studies, but previous approaches have usually either made assumptions that are not fully compatible with phylogenetic inference, or, where they have based inference on a phylogeny, have employed a procedure that requires this tree to be fixed.

**12. [Epidemic Reconstruction in a Phylogenetics Framework: Transmission Trees as Partitions of the Node Set](https://openalex.org/W2211601939)**

> We observe that, if one or more samples is taken from each host in an epidemic or outbreak and these are used to build a phylogeny, a transmission tree is equivalent to a partition of the set of nodes of this phylogeny, such that each partition element is a set of nodes that is connected in the full tree and contains all the tips corresponding to samples taken from one and only one host.

**13. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> ASTRAL-III limits the bipartition constraint set (X) to grow at most linearly with n and k.

**14. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> Moreover, it handles polytomies more efficiently than ASTRAL-II, exploits similarities between gene trees better, and uses several techniques to avoid searching parts of the search space that are mathematically guaranteed not to include the optimal tree.

**15. [The space of ultrametric phylogenetic trees](https://openalex.org/W1786054391)**

> The reliability of a phylogenetic inference method from genomic sequence data is ensured by its statistical consistency.

**16. [The space of ultrametric phylogenetic trees](https://openalex.org/W1786054391)**

> However, our results suggest that these basic requirements are not enough to distinguish between the two metric spaces we introduce and that the choice between metric spaces requires additional properties to be considered.
