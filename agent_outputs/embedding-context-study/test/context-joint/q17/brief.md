# Which assumptions distinguish likelihood and distance methods for phylogenetic tree reconstruction?

## Findings

“The MCC method assumes that the sampled, fully resolved topology with the highest clade credibility is an adequate summary of the most probable clades, with parameter estimates from compatible sampled trees used to obtain the marginal distributions of parameters such as clade ages and branch lengths.” [W2766904389](https://openalex.org/W2766904389)

“I find that phylogenetic similarities between cladograms are most accurately depicted in tree spaces derived from information-theoretic tree distances or the quartet distance.” [W4200051093](https://openalex.org/W4200051093)

“Robinson-Foulds tree spaces exhibit prominent distortions and often fail to group trees according to phylogenetic similarity, whereas the strong influence of tree shape on the Kendall-Colijn distance makes its tree space unsuitable for many purposes.” [W4200051093](https://openalex.org/W4200051093)

“This issue has been long recognized; however, whether the potential for discordance between the species tree and gene trees impacts methods of rooting a phylogenetic tree has not been extensively studied.” [W2743986353](https://openalex.org/W2743986353)

“We show that roughly one-quarter of all the partitions we analyzed (23.5%) reject the SRH assumptions, and that for 25% of data sets, tree topologies inferred from all partitions differ significantly from topologies inferred using the subset of partitions that do not reject the SRH assumptions.” [W2974587813](https://openalex.org/W2974587813)

## Research directions

Compare likelihood optimization with heuristic approaches, measuring improved tree inference feasibility for larger sequence sets. [W3148521828](https://openalex.org/W3148521828)

Compare stationary, reversible, homogeneous (SRH) substitution models with recently developed models, measuring facilitates root inference without the need for an outgroup. [W1771294277](https://openalex.org/W1771294277)

## Open questions

- What are the specific assumptions of the recently developed models that facilitate root inference without the need for an outgroup?
- How do recent developments in substitution models impact the accuracy of phylogenetic tree reconstruction?

## Source excerpts

**1. [The Efficacy of Consensus Tree Methods for Summarizing Phylogenetic Relationships from a Posterior Sample of Trees Estimated from Morphological Data](https://openalex.org/W2766904389)**

> The MCC method assumes that the sampled, fully resolved topology with the highest clade credibility is an adequate summary of the most probable clades, with parameter estimates from compatible sampled trees used to obtain the marginal distributions of parameters such as clade ages and branch lengths.

**2. [The Efficacy of Consensus Tree Methods for Summarizing Phylogenetic Relationships from a Posterior Sample of Trees Estimated from Morphological Data](https://openalex.org/W2766904389)**

> Conversely, majority-rule consensus (MRC) trees represent a lower proportion of incorrect nodes when summarizing the same posterior samples of trees.

**3. [Robust Analysis of Phylogenetic Tree Space](https://openalex.org/W4200051093)**

> I find that phylogenetic similarities between cladograms are most accurately depicted in tree spaces derived from information-theoretic tree distances or the quartet distance.

**4. [Robust Analysis of Phylogenetic Tree Space](https://openalex.org/W4200051093)**

> Robinson-Foulds tree spaces exhibit prominent distortions and often fail to group trees according to phylogenetic similarity, whereas the strong influence of tree shape on the Kendall-Colijn distance makes its tree space unsuitable for many purposes.

**5. [New substitution models for rooting phylogenetic trees](https://openalex.org/W1771294277)**

> The root of a phylogenetic tree is fundamental to its biological interpretation, but standard substitution models do not provide any information on its position.

**6. [New substitution models for rooting phylogenetic trees](https://openalex.org/W1771294277)**

> Here, we describe two recently developed models that relax the usual assumptions of stationarity and reversibility, thereby facilitating root inference without the need for an outgroup.

**7. [Minimum variance rooting of phylogenetic trees and implications for species tree reconstruction](https://openalex.org/W2743986353)**

> This issue has been long recognized; however, whether the potential for discordance between the species tree and gene trees impacts methods of rooting a phylogenetic tree has not been extensively studied.

**8. [Extending the Conserved Phylogenetic Core of Archaea Disentangles the Evolution of the Third Domain of Life](https://openalex.org/W2127567371)**

> The sequencing of complete genomes allows using a variety of protein markers as an alternative to SSU rRNA.

**9. [Extending the Conserved Phylogenetic Core of Archaea Disentangles the Evolution of the Third Domain of Life](https://openalex.org/W2127567371)**

> The accurate analysis of these markers combined with desaturation approaches shed new light on the evolutionary history of Archaea and reveals that several relationships recovered in recent analyses are likely the consequence of tree reconstruction artifacts.

**10. [The Prevalence and Impact of Model Violations in Phylogenetic Analysis](https://openalex.org/W2974587813)**

> In phylogenetic inference, we commonly use models of substitution which assume that sequence evolution is stationary, reversible, and homogeneous (SRH).

**11. [The Prevalence and Impact of Model Violations in Phylogenetic Analysis](https://openalex.org/W2974587813)**

> We show that roughly one-quarter of all the partitions we analyzed (23.5%) reject the SRH assumptions, and that for 25% of data sets, tree topologies inferred from all partitions differ significantly from topologies inferred using the subset of partitions that do not reject the SRH assumptions.

**12. [Epidemic Reconstruction in a Phylogenetics Framework: Transmission Trees as Partitions of the Node Set](https://openalex.org/W2211601939)**

> The use of genetic data to reconstruct the transmission tree of infectious disease epidemics and outbreaks has been the subject of an increasing number of studies, but previous approaches have usually either made assumptions that are not fully compatible with phylogenetic inference, or, where they have based inference on a phylogeny, have employed a procedure that requires this tree to be fixed.

**13. [Epidemic Reconstruction in a Phylogenetics Framework: Transmission Trees as Partitions of the Node Set](https://openalex.org/W2211601939)**

> At the same time, the coalescent-based models of the pathogen population that are employed in the methods usually used for time-resolved phylogeny reconstruction are a considerable simplification of epidemic process, as they assume that pathogen lineages mix freely.

**14. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> Current paradigms for phylogenetic tree reconstruction rely on performing costly likelihood optimizations.

**15. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> With the aim of making tree inference feasible for problems involving more than a handful of sequences, inference under the maximum-likelihood paradigm integrates heuristic approaches to evaluate only a subset of all potential trees.
