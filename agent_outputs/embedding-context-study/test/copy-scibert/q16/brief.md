# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.” [W2338844082](https://openalex.org/W2338844082)

“Recent analyses of genomic sequence data suggest cross-species gene flow is common in both plants and animals, posing challenges to species tree estimation.” [W3001612159](https://openalex.org/W3001612159)

“Our results suggest that the majority-vote method based on gene tree topologies is more robust to gene flow than the UPGMA method based on coalescent times and both are more robust than likelihood assuming a multispecies coalescent (MSC) model with no cross-species gene flow.” [W3001612159](https://openalex.org/W3001612159)

“Similar to the problem of long-branch attraction, including more data via loci concatenation will only reinforce the support for the incorrect species tree.” [W2152293390](https://openalex.org/W2152293390)

“Species tree reconstruction from genomic data is increasingly performed using methods that account for sources of gene tree discordance such as incomplete lineage sorting.” [W2608378253](https://openalex.org/W2608378253)

## Research directions

Compare gene tree topologies with species tree methods, measuring robustness to gene flow. [W2338844082](https://openalex.org/W2338844082) [W2950847777](https://openalex.org/W2950847777)

Compare gene tree topologies with species tree methods, measuring accuracy of substitution rates. [W2346920492](https://openalex.org/W2346920492)

## Open questions

- What is the impact of cross-species gene flow on the accuracy of species tree estimation methods?
- How does the inclusion of more data via loci concatenation affect the robustness of species tree estimation methods?

## Source excerpts

**1. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.

**2. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> Our approach connects to a generalization of the STAR method of Liu, Pearl, and Edwards, and a previous theoretical analysis of it.

**3. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> Fully Bayesian multispecies coalescent (MSC) methods like *BEAST estimate species trees from multiple sequence alignments.

**4. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> A common heuristic is concatenation, which assumes that the evolutionary history of each gene tree is identical to the species tree.

**5. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> We find anomalous gene trees on three-taxon rooted trees and on four-taxon unrooted trees.

**6. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> These anomalous trees do not exist under ILS only, but appear because of gene flow.

**7. [The Impact of Cross-Species Gene Flow on Species Tree Estimation](https://openalex.org/W3001612159)**

> Recent analyses of genomic sequence data suggest cross-species gene flow is common in both plants and animals, posing challenges to species tree estimation.

**8. [The Impact of Cross-Species Gene Flow on Species Tree Estimation](https://openalex.org/W3001612159)**

> Our results suggest that the majority-vote method based on gene tree topologies is more robust to gene flow than the UPGMA method based on coalescent times and both are more robust than likelihood assuming a multispecies coalescent (MSC) model with no cross-species gene flow.

**9. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).

**10. [Detecting the Anomaly Zone in Species Trees and Evidence for a Misleading Signal in Higher-Level Skink Phylogeny (Squamata: Scincidae).](https://openalex.org/W2152293390)**

> The anomaly zone, defined by the presence of gene tree topologies that are more probable than the true species tree, presents a major challenge to the accurate resolution of many parts of the Tree of Life.

**11. [Detecting the Anomaly Zone in Species Trees and Evidence for a Misleading Signal in Higher-Level Skink Phylogeny (Squamata: Scincidae).](https://openalex.org/W2152293390)**

> Similar to the problem of long-branch attraction, including more data via loci concatenation will only reinforce the support for the incorrect species tree.

**12. [Phylogenomic branch length estimation using quartets](https://openalex.org/W4382632033)**

> Modern phylogenomic analyses often use methods that account for the heterogeneity of evolutionary histories across the genome due to processes such as incomplete lineage sorting.

**13. [Phylogenomic branch length estimation using quartets](https://openalex.org/W4382632033)**

> However, these methods typically do not generate branch lengths in units that are usable by downstream applications, forcing phylogenomic analyses to resort to alternative shortcuts such as estimating branch lengths by concatenating gene alignments into a supermatrix.

**14. [On the Robustness to Gene Tree Estimation Error (or lack thereof) of Coalescent-Based Species Tree Methods](https://openalex.org/W2099882047)**

> The estimation of species trees using multiple loci has become increasingly common.

**15. [On the Robustness to Gene Tree Estimation Error (or lack thereof) of Coalescent-Based Species Tree Methods](https://openalex.org/W2099882047)**

> Because different loci can have different phylogenetic histories (reflected in different gene tree topologies) for multiple biological causes, new approaches to species tree estimation have been developed that take gene tree heterogeneity into account.

**16. [Species Tree Estimation Using ASTRAL: How Many Genes Are Enough?](https://openalex.org/W2608378253)**

> Species tree reconstruction from genomic data is increasingly performed using methods that account for sources of gene tree discordance such as incomplete lineage sorting.

**17. [Species Tree Estimation Using ASTRAL: How Many Genes Are Enough?](https://openalex.org/W2608378253)**

> Our results indicate that ASTRAL requires gene trees to reconstruct the species tree correctly with high probability where is the number of species and is the length of the shortest branch in the species tree.

**18. [The Effects of Partitioning on Phylogenetic Inference](https://openalex.org/W2000800475)**

> Despite its popularity, there have been few systematic studies of its effects on phylogenetic inference, and there have been no studies that compare the effects of different approaches to partitioning across many empirical data sets.

**19. [The Effects of Partitioning on Phylogenetic Inference](https://openalex.org/W2000800475)**

> Most notably, we find occasional instances where the use of a suboptimal partitioning scheme produces highly supported but incorrect nodes in the tree.

**20. [Accurate Inference of Tree Topologies from Multiple Sequence Alignments Using Deep Learning](https://openalex.org/W2973043487)**

> Recently, deep learning techniques have made inroads on a number of both new and longstanding problems in biological research.

**21. [Accurate Inference of Tree Topologies from Multiple Sequence Alignments Using Deep Learning](https://openalex.org/W2973043487)**

> We show that our approach is highly accurate on simulated data, often outperforming traditional methods, and is remarkably robust to bias-inducing regions of parameter space such as the Felsenstein zone and the Farris zone.

**22. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> Due to incomplete lineage sorting, hybridization, and horizontal gene transfer, the gene trees for these loci may often have topologies that differ from each other and from the species tree.

**23. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> Using a series of simulation experiments and empirical analyses, we demonstrate that when topological incongruence between gene trees and the species tree is not accounted for, the temporal duration of branches in regions of the species tree that are affected by incongruence is underestimated, whilst the duration of other branches is considerably overestimated.

**24. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> Our findings suggest that heuristic approaches relying on site-pattern counts or gene-tree topologies struggle to differentiate ghost introgression from introgression between sampled non-sister species, frequently leading to incorrect identification of donor and recipient species.

**25. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> The full-likelihood method BPP uses multilocus sequence alignments directly-hence taking into account both gene-tree topologies and branch lengths, by contrast, is capable of detecting ghost introgression in phylogenomic datasets.
