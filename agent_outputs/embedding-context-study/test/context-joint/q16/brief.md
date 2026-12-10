# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.” [W2338844082](https://openalex.org/W2338844082)

“Furthermore, although different methods showed largely congruent results, we found that a supermatrix method using data partitioning with site‐homogenous models potentially outperformed a supermatrix method using the CAT‐GTR model and multispecies‐coalescent approaches when the amount of missing data varies in a data set and when taxa susceptible to LBA are included in the analyses.” [W2489378519](https://openalex.org/W2489378519)

“Species tree reconstruction from genomic data is increasingly performed using methods that account for sources of gene tree discordance such as incomplete lineage sorting.” [W2608378253](https://openalex.org/W2608378253)

“Our results indicate that ASTRAL requires gene trees to reconstruct the species tree correctly with high probability where is the number of species and is the length of the shortest branch in the species tree.” [W2608378253](https://openalex.org/W2608378253)

“We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).” [W2940467071](https://openalex.org/W2940467071)

## Research directions

Compare supermatrix method using the CAT-GTR model and multispecies‐coalescent approaches with supermatrix method using site‐homogenous models, measuring better performance when the amount of missing data varies in a data set and when taxa susceptible to LBA are included in the analyses. [W2338844082](https://openalex.org/W2338844082) [W2489378519](https://openalex.org/W2489378519)

Compare concatenation with gene trees with decreasing resolution, measuring generally consistent topology, increased confidence for specific bipartitions. [W2099882047](https://openalex.org/W2099882047) [W2529349860](https://openalex.org/W2529349860)

## Open questions

- What is the impact of horizontal gene transfer on the accuracy of species tree reconstruction?
- How does the amount of missing data affect the performance of supermatrix methods?

## Source excerpts

**1. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.

**2. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> Our approach connects to a generalization of the STAR method of Liu, Pearl, and Edwards, and a previous theoretical analysis of it.

**3. [Phylogenomics of tubeworms (Siboglinidae, Annelida) and comparative performance of different reconstruction methods](https://openalex.org/W2489378519)**

> Furthermore, although different methods showed largely congruent results, we found that a supermatrix method using data partitioning with site‐homogenous models potentially outperformed a supermatrix method using the CAT‐GTR model and multispecies‐coalescent approaches when the amount of missing data varies in a data set and when taxa susceptible to LBA are included in the analyses.

**4. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> Fully Bayesian multispecies coalescent (MSC) methods like *BEAST estimate species trees from multiple sequence alignments.

**5. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> A common heuristic is concatenation, which assumes that the evolutionary history of each gene tree is identical to the species tree.

**6. [StarBeast3: Adaptive Parallelized Bayesian Inference under the Multispecies Coalescent](https://openalex.org/W4211021214)**

> Bayesian multispecies coalescent (MSC) methods address these issues.

**7. [StarBeast3: Adaptive Parallelized Bayesian Inference under the Multispecies Coalescent](https://openalex.org/W4211021214)**

> However, this approach comes at the cost of increased computational demand.

**8. [On the Robustness to Gene Tree Estimation Error (or lack thereof) of Coalescent-Based Species Tree Methods](https://openalex.org/W2099882047)**

> The estimation of species trees using multiple loci has become increasingly common.

**9. [On the Robustness to Gene Tree Estimation Error (or lack thereof) of Coalescent-Based Species Tree Methods](https://openalex.org/W2099882047)**

> Because different loci can have different phylogenetic histories (reflected in different gene tree topologies) for multiple biological causes, new approaches to species tree estimation have been developed that take gene tree heterogeneity into account.

**10. [Species Tree Estimation Using ASTRAL: How Many Genes Are Enough?](https://openalex.org/W2608378253)**

> Species tree reconstruction from genomic data is increasingly performed using methods that account for sources of gene tree discordance such as incomplete lineage sorting.

**11. [Species Tree Estimation Using ASTRAL: How Many Genes Are Enough?](https://openalex.org/W2608378253)**

> Our results indicate that ASTRAL requires gene trees to reconstruct the species tree correctly with high probability where is the number of species and is the length of the shortest branch in the species tree.

**12. [Accounting for Uncertainty in Gene Tree Estimation: Summary-Coalescent Species Tree Inference in a Challenging Radiation of Australian Lizards](https://openalex.org/W2529349860)**

> We identify a well-supported topology based on all loci and find that a relatively small number of high-resolution gene trees can be sufficient to converge on the same topology.

**13. [Accounting for Uncertainty in Gene Tree Estimation: Summary-Coalescent Species Tree Inference in a Challenging Radiation of Australian Lizards](https://openalex.org/W2529349860)**

> Adding gene trees with decreasing resolution produced a generally consistent topology, and increased confidence for specific bipartitions that were poorly supported when using a small number of informative loci.

**14. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).

**15. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> This topology is corroborated by patterns of insertions for 4274 CR1 retroelements identified from multispecies whole-genome screening, and is robustly supported by phylogenomic subsampling analyses, with MP-EST demonstrating particularly consistent performance across subsampling replicates as compared to ASTRAL.

**16. [Gene Tree Discordance Causes Apparent Substitution Rate Variation](https://openalex.org/W2289619055)**

> Discordance has been found to be rampant in genome-wide data sets, often due to incomplete lineage sorting (ILS).

**17. [Gene Tree Discordance Causes Apparent Substitution Rate Variation](https://openalex.org/W2289619055)**

> Such substitutions have to be resolved by proposing multiple substitutions on the species tree, and we therefore refer to this phenomenon as Substitutions Produced by ILS (SPILS).

**18. [Time‐dependent estimates of molecular evolutionary rates: evidence and causes](https://openalex.org/W2255134164)**

> We are writing in response to a recent critique by Emerson & Hickerson (2015), who challenge the evidence of a time-dependent bias in molecular rate estimates.

**19. [Impacts of Inference Method and Data set Filtering on Phylogenomic Resolution in a Rapid Radiation of Ground Squirrels (Xerinae: Marmotini)](https://openalex.org/W2889958510)**

> Persistent discordance was found in topology and bootstrap support between concatenation- and coalescent-based inferences; among methods within the coalescent framework; and within all methods in response to different filtering scenarios.

**20. [Dissecting Incongruence between Concatenation- and Quartet-Based Approaches in Phylogenomic Data](https://openalex.org/W3132215050)**

> Comparison of inconsistent and consistent genes using a variety of metrics (e.g., evolutionary rate, gene tree topology, distribution of branch lengths, hidden paralogy, and gene tree discordance) showed that inconsistent genes are more likely to recover neither T1 nor T2 and have higher levels of gene tree discordance than consistent genes.

**21. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> Gene flow violates the assumption that ILS is the sole source of gene tree conflict.

**22. [Congruence and Conflict in the Higher-Level Phylogenetics of Squamate Reptiles: An Expanded Phylogenomic Perspective](https://openalex.org/W3043326908)**

> This seeming paradox, whereby larger data sets both increase statistical confidence and uncover significant discordance, suggests that understanding sources of conflict is important for accurate reconstruction of evolutionary history.

**23. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> Due to incomplete lineage sorting, hybridization, and horizontal gene transfer, the gene trees for these loci may often have topologies that differ from each other and from the species tree.

**24. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> The effect of these topological incongruences on divergence time estimation has not been fully investigated.

**25. [Phylogenomic comparative methods: Accurate evolutionary inferences in the presence of gene tree discordance](https://openalex.org/W4377292785)**

> The application of standard comparative methods to species histories containing discordance leads to incorrect inferences about the timing, direction, and rate of evolution.

**26. [Polymorphism-Aware Species Trees with Advanced Mutation Models, Bootstrap, and Rate Heterogeneity](https://openalex.org/W2951691340)**

> We introduced a polymorphism-aware phylogenetic model (PoMo), which overcomes this limitation and scales well with the increasing amount of sequence data whereas accounting for present and ancestral polymorphisms.

**27. [Polymorphism-Aware Species Trees with Advanced Mutation Models, Bootstrap, and Rate Heterogeneity](https://openalex.org/W2951691340)**

> PoMo circumvents handling of gene trees and directly infers species trees from allele frequency data.
