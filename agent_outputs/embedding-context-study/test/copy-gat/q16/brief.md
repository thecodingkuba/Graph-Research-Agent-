# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.” [W2338844082](https://openalex.org/W2338844082)

“We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).” [W2940467071](https://openalex.org/W2940467071)

“This topology is corroborated by patterns of insertions for 4274 CR1 retroelements identified from multispecies whole-genome screening, and is robustly supported by phylogenomic subsampling analyses, with MP-EST demonstrating particularly consistent performance across subsampling replicates as compared to ASTRAL.” [W2940467071](https://openalex.org/W2940467071)

“Because different loci can have different phylogenetic histories (reflected in different gene tree topologies) for multiple biological causes, new approaches to species tree estimation have been developed that take gene tree heterogeneity into account.” [W2099882047](https://openalex.org/W2099882047)

“Adding gene trees with decreasing resolution produced a generally consistent topology, and increased confidence for specific bipartitions that were poorly supported when using a small number of informative loci.” [W2529349860](https://openalex.org/W2529349860)

## Research directions

Compare ASTRAL-Pro with ASTRAL-II, measuring robustness of the topology across marker types and subsampling replicates. [W2940467071](https://openalex.org/W2940467071) [W2099882047](https://openalex.org/W2099882047)

Compare RAxML-NG with ExaML, measuring accelerated phylogenetic inference. [W2949367299](https://openalex.org/W2949367299)

## Open questions

- What is the impact of cross-species gene flow on species tree estimation methods?
- How does incomplete lineage sorting (ILS) affect the accuracy of species tree reconstruction?

## Source excerpts

**1. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.

**2. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> Our approach connects to a generalization of the STAR method of Liu, Pearl, and Edwards, and a previous theoretical analysis of it.

**3. [Species Tree Estimation Using ASTRAL: How Many Genes Are Enough?](https://openalex.org/W2608378253)**

> One popular method for reconstructing species trees from unrooted gene tree topologies is ASTRAL.

**4. [ASTRAL-Pro: Quartet-Based Species-Tree Inference despite Paralogy](https://openalex.org/W3083304049)**

> We then introduce a method called ASTRAL-Pro (ASTRAL for PaRalogs and Orthologs) to find the species tree that optimizes our quartet similarity measure using dynamic programing.

**5. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> Due to incomplete lineage sorting, hybridization, and horizontal gene transfer, the gene trees for these loci may often have topologies that differ from each other and from the species tree.

**6. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> The effect of these topological incongruences on divergence time estimation has not been fully investigated.

**7. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).

**8. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> This topology is corroborated by patterns of insertions for 4274 CR1 retroelements identified from multispecies whole-genome screening, and is robustly supported by phylogenomic subsampling analyses, with MP-EST demonstrating particularly consistent performance across subsampling replicates as compared to ASTRAL.

**9. [Gene Tree Discordance Causes Apparent Substitution Rate Variation](https://openalex.org/W2289619055)**

> Discordance has been found to be rampant in genome-wide data sets, often due to incomplete lineage sorting (ILS).

**10. [Gene Tree Discordance Causes Apparent Substitution Rate Variation](https://openalex.org/W2289619055)**

> Such substitutions have to be resolved by proposing multiple substitutions on the species tree, and we therefore refer to this phenomenon as Substitutions Produced by ILS (SPILS).

**11. [Detecting the Anomaly Zone in Species Trees and Evidence for a Misleading Signal in Higher-Level Skink Phylogeny (Squamata: Scincidae).](https://openalex.org/W2152293390)**

> The anomaly zone, defined by the presence of gene tree topologies that are more probable than the true species tree, presents a major challenge to the accurate resolution of many parts of the Tree of Life.

**12. [Detecting the Anomaly Zone in Species Trees and Evidence for a Misleading Signal in Higher-Level Skink Phylogeny (Squamata: Scincidae).](https://openalex.org/W2152293390)**

> Similar to the problem of long-branch attraction, including more data via loci concatenation will only reinforce the support for the incorrect species tree.

**13. [Dissecting Incongruence between Concatenation- and Quartet-Based Approaches in Phylogenomic Data](https://openalex.org/W3132215050)**

> Topological conflict or incongruence is widespread in phylogenomic data.

**14. [Dissecting Incongruence between Concatenation- and Quartet-Based Approaches in Phylogenomic Data](https://openalex.org/W3132215050)**

> Concatenation- and coalescent-based approaches often result in incongruent topologies, but the causes of this conflict can be difficult to characterize.

**15. [On the Robustness to Gene Tree Estimation Error (or lack thereof) of Coalescent-Based Species Tree Methods](https://openalex.org/W2099882047)**

> Because different loci can have different phylogenetic histories (reflected in different gene tree topologies) for multiple biological causes, new approaches to species tree estimation have been developed that take gene tree heterogeneity into account.

**16. [On the Robustness to Gene Tree Estimation Error (or lack thereof) of Coalescent-Based Species Tree Methods](https://openalex.org/W2099882047)**

> Among these multiple causes, incomplete lineage sorting (ILS), modeled by the multi-species coalescent, is potentially the most common cause of gene tree heterogeneity, and much of the focus of the recent literature has been on how to estimate species trees in the presence of ILS.

**17. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> BACKGROUND: Evolutionary histories can be discordant across the genome, and such discordances need to be considered in reconstructing the species phylogeny.

**18. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> ASTRAL-III limits the bipartition constraint set (X) to grow at most linearly with n and k.

**19. [Accounting for Uncertainty in Gene Tree Estimation: Summary-Coalescent Species Tree Inference in a Challenging Radiation of Australian Lizards](https://openalex.org/W2529349860)**

> We identify a well-supported topology based on all loci and find that a relatively small number of high-resolution gene trees can be sufficient to converge on the same topology.

**20. [Accounting for Uncertainty in Gene Tree Estimation: Summary-Coalescent Species Tree Inference in a Challenging Radiation of Australian Lizards](https://openalex.org/W2529349860)**

> Adding gene trees with decreasing resolution produced a generally consistent topology, and increased confidence for specific bipartitions that were poorly supported when using a small number of informative loci.

**21. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> This is an inconsistent estimator of species tree topology, a worse estimator of divergence times, and induces spurious substitution rate variation when incomplete lineage sorting is present.

**22. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> Fully Bayesian multispecies coalescent (MSC) methods like *BEAST estimate species trees from multiple sequence alignments.

**23. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> Gene flow violates the assumption that ILS is the sole source of gene tree conflict.

**24. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> In other words, species tree methods can be inconsistent under gene flow.

**25. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> Our findings suggest that heuristic approaches relying on site-pattern counts or gene-tree topologies struggle to differentiate ghost introgression from introgression between sampled non-sister species, frequently leading to incorrect identification of donor and recipient species.

**26. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> The full-likelihood method BPP uses multilocus sequence alignments directly-hence taking into account both gene-tree topologies and branch lengths, by contrast, is capable of detecting ghost introgression in phylogenomic datasets.

**27. [NANUQ: a method for inferring species networks from gene trees under the coalescent model](https://openalex.org/W2945350688)**

> We propose a new algorithm for statistical inference of a level-1 species network under this model, from data consisting of gene tree topologies, and provide the theoretical justification for it.

**28. [Adaptive RAxML-NG: Accelerating Phylogenetic Inference under Maximum Likelihood using Dataset Difficulty](https://openalex.org/W4387420599)**

> While the likelihood surface exhibits multiple locally optimal peaks in this case, a small proportion of them is significantly better.

**29. [Evaluating Fast Maximum Likelihood-Based Phylogenetic Programs Using Empirical Phylogenomic Data Sets](https://openalex.org/W2949367299)**

> Interestingly, single-gene trees inferred by the three programs yielded comparable coalescent-based species tree estimations.

**30. [Evaluating Fast Maximum Likelihood-Based Phylogenetic Programs Using Empirical Phylogenomic Data Sets](https://openalex.org/W2949367299)**

> For concatenation-based species tree inference, IQ-TREE consistently achieved the best-observed likelihoods for all data sets, and RAxML/ExaML was a close second.

**31. [The Impact of Cross-Species Gene Flow on Species Tree Estimation](https://openalex.org/W3001612159)**

> Several species tree estimation methods are examined, including the majority-vote method based on the most common gene tree topology (with either the true or reconstructed gene trees used), the UPGMA method based on the average sequence distances (or average coalescent times) between species, and the full-likelihood method based on multilocus sequence data.
