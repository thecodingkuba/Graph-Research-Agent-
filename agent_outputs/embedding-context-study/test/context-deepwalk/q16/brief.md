# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.” [W2338844082](https://openalex.org/W2338844082)

“Our approach connects to a generalization of the STAR method of Liu, Pearl, and Edwards, and a previous theoretical analysis of it.” [W2338844082](https://openalex.org/W2338844082)

“Fully Bayesian multispecies coalescent (MSC) methods like *BEAST estimate species trees from multiple sequence alignments.” [W2950847777](https://openalex.org/W2950847777)

“A common heuristic is concatenation, which assumes that the evolutionary history of each gene tree is identical to the species tree.” [W2950847777](https://openalex.org/W2950847777)

“Due to incomplete lineage sorting, hybridization, and horizontal gene transfer, the gene trees for these loci may often have topologies that differ from each other and from the species tree.” [W4210964506](https://openalex.org/W4210964506)

## Research directions

Compare astral-pro with astral, measuring species tree topology inference accuracy and consistency. [W2608378253](https://openalex.org/W2608378253) [W3083304049](https://openalex.org/W3083304049) [W2950847777](https://openalex.org/W2950847777)

## Open questions

- What is the effect of gene flow on the accuracy of species tree inference methods?
- How does incomplete lineage sorting (ILS) influence the topology of gene trees and species trees?

## Source excerpts

**1. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.

**2. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> Our approach connects to a generalization of the STAR method of Liu, Pearl, and Edwards, and a previous theoretical analysis of it.

**3. [Species Tree Estimation Using ASTRAL: How Many Genes Are Enough?](https://openalex.org/W2608378253)**

> One popular method for reconstructing species trees from unrooted gene tree topologies is ASTRAL.

**4. [ASTRAL-Pro: Quartet-Based Species-Tree Inference despite Paralogy](https://openalex.org/W3083304049)**

> We then introduce a method called ASTRAL-Pro (ASTRAL for PaRalogs and Orthologs) to find the species tree that optimizes our quartet similarity measure using dynamic programing.

**5. [STAG: Species Tree Inference from All Genes](https://openalex.org/W2793316497)**

> However, species tree inference from molecular sequence data is complicated by gene duplication events that limit the availably of suitable data for phylogenetic reconstruction.

**6. [STAG: Species Tree Inference from All Genes](https://openalex.org/W2793316497)**

> Here we propose a novel method for species tree inference called STAG that is specifically designed to leverage data from multi-copy gene families.

**7. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> We find anomalous gene trees on three-taxon rooted trees and on four-taxon unrooted trees.

**8. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> These anomalous trees do not exist under ILS only, but appear because of gene flow.

**9. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> Fully Bayesian multispecies coalescent (MSC) methods like *BEAST estimate species trees from multiple sequence alignments.

**10. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> A common heuristic is concatenation, which assumes that the evolutionary history of each gene tree is identical to the species tree.

**11. [Accounting for Uncertainty in Gene Tree Estimation: Summary-Coalescent Species Tree Inference in a Challenging Radiation of Australian Lizards](https://openalex.org/W2529349860)**

> We identify a well-supported topology based on all loci and find that a relatively small number of high-resolution gene trees can be sufficient to converge on the same topology.

**12. [Accounting for Uncertainty in Gene Tree Estimation: Summary-Coalescent Species Tree Inference in a Challenging Radiation of Australian Lizards](https://openalex.org/W2529349860)**

> Adding gene trees with decreasing resolution produced a generally consistent topology, and increased confidence for specific bipartitions that were poorly supported when using a small number of informative loci.

**13. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> Due to incomplete lineage sorting, hybridization, and horizontal gene transfer, the gene trees for these loci may often have topologies that differ from each other and from the species tree.

**14. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> The effect of these topological incongruences on divergence time estimation has not been fully investigated.

**15. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> There are many available methods to infer phylogenies, and these have various advantages and disadvantages, but few unbiased comparisons of the range of approaches have been made.

**16. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> Conclusions: We recommend three approaches, depending on requirements for accuracy and computational time.

**17. [Gene Tree Discordance Causes Apparent Substitution Rate Variation](https://openalex.org/W2289619055)**

> Discordance has been found to be rampant in genome-wide data sets, often due to incomplete lineage sorting (ILS).

**18. [Gene Tree Discordance Causes Apparent Substitution Rate Variation](https://openalex.org/W2289619055)**

> Such substitutions have to be resolved by proposing multiple substitutions on the species tree, and we therefore refer to this phenomenon as Substitutions Produced by ILS (SPILS).

**19. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).

**20. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> This topology is corroborated by patterns of insertions for 4274 CR1 retroelements identified from multispecies whole-genome screening, and is robustly supported by phylogenomic subsampling analyses, with MP-EST demonstrating particularly consistent performance across subsampling replicates as compared to ASTRAL.

**21. [Adaptive RAxML-NG: Accelerating Phylogenetic Inference under Maximum Likelihood using Dataset Difficulty](https://openalex.org/W4387420599)**

> While the likelihood surface exhibits multiple locally optimal peaks in this case, a small proportion of them is significantly better.

**22. [On the Robustness to Gene Tree Estimation Error (or lack thereof) of Coalescent-Based Species Tree Methods](https://openalex.org/W2099882047)**

> Because different loci can have different phylogenetic histories (reflected in different gene tree topologies) for multiple biological causes, new approaches to species tree estimation have been developed that take gene tree heterogeneity into account.

**23. [On the Robustness to Gene Tree Estimation Error (or lack thereof) of Coalescent-Based Species Tree Methods](https://openalex.org/W2099882047)**

> Among these multiple causes, incomplete lineage sorting (ILS), modeled by the multi-species coalescent, is potentially the most common cause of gene tree heterogeneity, and much of the focus of the recent literature has been on how to estimate species trees in the presence of ILS.

**24. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> Our findings suggest that heuristic approaches relying on site-pattern counts or gene-tree topologies struggle to differentiate ghost introgression from introgression between sampled non-sister species, frequently leading to incorrect identification of donor and recipient species.

**25. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> The full-likelihood method BPP uses multilocus sequence alignments directly-hence taking into account both gene-tree topologies and branch lengths, by contrast, is capable of detecting ghost introgression in phylogenomic datasets.

**26. [NANUQ: a method for inferring species networks from gene trees under the coalescent model](https://openalex.org/W2945350688)**

> We propose a new algorithm for statistical inference of a level-1 species network under this model, from data consisting of gene tree topologies, and provide the theoretical justification for it.

**27. [StarBeast3: Adaptive Parallelized Bayesian Inference under the Multispecies Coalescent](https://openalex.org/W4211021214)**

> However, this approach makes for a biased estimator of branch lengths and substitution rates and an inconsistent estimator of tree topology.

**28. [StarBeast3: Adaptive Parallelized Bayesian Inference under the Multispecies Coalescent](https://openalex.org/W4211021214)**

> However, this approach comes at the cost of increased computational demand.

**29. [Phytop: a tool for visualizing and recognizing signals of incomplete lineage sorting and hybridization using species trees output from ASTRAL](https://openalex.org/W4404580459)**

> By defining ILS and IH indices to quantify ILS and IH, this tool can detect the extent of ILS and IH among lineages with high reliability, and can visualize them based on the gene tree topology patterns constructed using ASTRAL.

**30. [Phytop: a tool for visualizing and recognizing signals of incomplete lineage sorting and hybridization using species trees output from ASTRAL](https://openalex.org/W4404580459)**

> We tested Phytop extensively using both simulated and real data, and found that it enables users to quickly and conveniently estimate the extent of ILS and IH, thus clarifying the phylogenetic uncertainty.
