# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.” [W2338844082](https://openalex.org/W2338844082)

“Due to incomplete lineage sorting, hybridization, and horizontal gene transfer, the gene trees for these loci may often have topologies that differ from each other and from the species tree.” [W4210964506](https://openalex.org/W4210964506)

“We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).” [W2940467071](https://openalex.org/W2940467071)

“We identify a well-supported topology based on all loci and find that a relatively small number of high-resolution gene trees can be sufficient to converge on the same topology.” [W2529349860](https://openalex.org/W2529349860)

“This is an inconsistent estimator of species tree topology, a worse estimator of divergence times, and induces spurious substitution rate variation when incomplete lineage sorting is present.” [W2950847777](https://openalex.org/W2950847777)

## Research directions

Compare astral with astral-pro, measuring compare the performance of ASTRAL and ASTRAL-Pro in reconstructing species trees from gene tree topologies. [W2338844082](https://openalex.org/W2338844082) [W2608378253](https://openalex.org/W2608378253) [W3083304049](https://openalex.org/W3083304049)

Compare astral-pro with astral, measuring evaluate the improvement of ASTRAL-Pro over ASTRAL in handling paralogous and orthologous genes. [W2793316497](https://openalex.org/W2793316497)

## Open questions

- What is the impact of gene flow on the accuracy of species tree reconstruction methods?
- How does the presence of ghost introgression affect the detection of introgression between non-sister species?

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

**7. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> Due to incomplete lineage sorting, hybridization, and horizontal gene transfer, the gene trees for these loci may often have topologies that differ from each other and from the species tree.

**8. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> The effect of these topological incongruences on divergence time estimation has not been fully investigated.

**9. [On the Robustness to Gene Tree Estimation Error (or lack thereof) of Coalescent-Based Species Tree Methods](https://openalex.org/W2099882047)**

> Because different loci can have different phylogenetic histories (reflected in different gene tree topologies) for multiple biological causes, new approaches to species tree estimation have been developed that take gene tree heterogeneity into account.

**10. [On the Robustness to Gene Tree Estimation Error (or lack thereof) of Coalescent-Based Species Tree Methods](https://openalex.org/W2099882047)**

> Among these multiple causes, incomplete lineage sorting (ILS), modeled by the multi-species coalescent, is potentially the most common cause of gene tree heterogeneity, and much of the focus of the recent literature has been on how to estimate species trees in the presence of ILS.

**11. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).

**12. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> This topology is corroborated by patterns of insertions for 4274 CR1 retroelements identified from multispecies whole-genome screening, and is robustly supported by phylogenomic subsampling analyses, with MP-EST demonstrating particularly consistent performance across subsampling replicates as compared to ASTRAL.

**13. [Accounting for Uncertainty in Gene Tree Estimation: Summary-Coalescent Species Tree Inference in a Challenging Radiation of Australian Lizards](https://openalex.org/W2529349860)**

> We identify a well-supported topology based on all loci and find that a relatively small number of high-resolution gene trees can be sufficient to converge on the same topology.

**14. [Accounting for Uncertainty in Gene Tree Estimation: Summary-Coalescent Species Tree Inference in a Challenging Radiation of Australian Lizards](https://openalex.org/W2529349860)**

> Adding gene trees with decreasing resolution produced a generally consistent topology, and increased confidence for specific bipartitions that were poorly supported when using a small number of informative loci.

**15. [Gene Tree Discordance Causes Apparent Substitution Rate Variation](https://openalex.org/W2289619055)**

> Discordance has been found to be rampant in genome-wide data sets, often due to incomplete lineage sorting (ILS).

**16. [Gene Tree Discordance Causes Apparent Substitution Rate Variation](https://openalex.org/W2289619055)**

> Such substitutions have to be resolved by proposing multiple substitutions on the species tree, and we therefore refer to this phenomenon as Substitutions Produced by ILS (SPILS).

**17. [Detecting the Anomaly Zone in Species Trees and Evidence for a Misleading Signal in Higher-Level Skink Phylogeny (Squamata: Scincidae).](https://openalex.org/W2152293390)**

> The anomaly zone, defined by the presence of gene tree topologies that are more probable than the true species tree, presents a major challenge to the accurate resolution of many parts of the Tree of Life.

**18. [Detecting the Anomaly Zone in Species Trees and Evidence for a Misleading Signal in Higher-Level Skink Phylogeny (Squamata: Scincidae).](https://openalex.org/W2152293390)**

> Similar to the problem of long-branch attraction, including more data via loci concatenation will only reinforce the support for the incorrect species tree.

**19. [Dissecting Incongruence between Concatenation- and Quartet-Based Approaches in Phylogenomic Data](https://openalex.org/W3132215050)**

> Topological conflict or incongruence is widespread in phylogenomic data.

**20. [Dissecting Incongruence between Concatenation- and Quartet-Based Approaches in Phylogenomic Data](https://openalex.org/W3132215050)**

> Concatenation- and coalescent-based approaches often result in incongruent topologies, but the causes of this conflict can be difficult to characterize.

**21. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> This is an inconsistent estimator of species tree topology, a worse estimator of divergence times, and induces spurious substitution rate variation when incomplete lineage sorting is present.

**22. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> Fully Bayesian multispecies coalescent (MSC) methods like *BEAST estimate species trees from multiple sequence alignments.

**23. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> Gene flow violates the assumption that ILS is the sole source of gene tree conflict.

**24. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> In other words, species tree methods can be inconsistent under gene flow.

**25. [The phylogenomic forest of bird trees contains a hard polytomy at the root of Neoaves](https://openalex.org/W2525250298)**

> The early neoavian polytomy coincides with the Cretaceous–Paleogene (K‐Pg) mass extinction and is, to my knowledge, the first empirical example of a hard polytomy.

**26. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> BACKGROUND: Evolutionary histories can be discordant across the genome, and such discordances need to be considered in reconstructing the species phylogeny.

**27. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> ASTRAL-III limits the bipartition constraint set (X) to grow at most linearly with n and k.

**28. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> Our findings suggest that heuristic approaches relying on site-pattern counts or gene-tree topologies struggle to differentiate ghost introgression from introgression between sampled non-sister species, frequently leading to incorrect identification of donor and recipient species.

**29. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> The full-likelihood method BPP uses multilocus sequence alignments directly-hence taking into account both gene-tree topologies and branch lengths, by contrast, is capable of detecting ghost introgression in phylogenomic datasets.

**30. [NANUQ: a method for inferring species networks from gene trees under the coalescent model](https://openalex.org/W2945350688)**

> We propose a new algorithm for statistical inference of a level-1 species network under this model, from data consisting of gene tree topologies, and provide the theoretical justification for it.
