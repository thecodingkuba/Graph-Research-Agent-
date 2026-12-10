# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.” [W2338844082](https://openalex.org/W2338844082)

“Furthermore, although different methods showed largely congruent results, we found that a supermatrix method using data partitioning with site‐homogenous models potentially outperformed a supermatrix method using the CAT‐GTR model and multispecies‐coalescent approaches when the amount of missing data varies in a data set and when taxa susceptible to LBA are included in the analyses.” [W2489378519](https://openalex.org/W2489378519)

“Fully Bayesian multispecies coalescent (MSC) methods like *BEAST estimate species trees from multiple sequence alignments.” [W2950847777](https://openalex.org/W2950847777)

“Bayesian multispecies coalescent (MSC) methods address these issues.” [W4211021214](https://openalex.org/W4211021214)

“We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).” [W2940467071](https://openalex.org/W2940467071)

## Research directions

Compare supermatrix method using data partitioning with site‐homogenous models with supermatrix method using the CAT‐GTR model and multispecies‐coalescent approaches, measuring outperforms the comparator when the amount of missing data varies in a data set and when taxa susceptible to LBA are included in the data. [W2489378519](https://openalex.org/W2489378519)

Compare fully Bayesian multispecies coalescent (MSC) methods like *BEAST with concatenation, which assumes that the evolutionary history of each gene tree is identical to the species tree, measuring estimate species trees from multiple sequence alignments. [W2950847777](https://openalex.org/W2950847777) [W4211021214](https://openalex.org/W4211021214)

## Open questions

- What are the specific conditions under which the supermatrix method using data partitioning with site‐homogenous models outperforms the supermatrix method using the CAT‐GTR model and multispecies‐coalescent approaches?
- How does the performance of fully Bayesian multispecies coalescent (MSC) methods like *BEAST compare to concatenation in terms of estimating species trees from multiple sequence alignments?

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

**8. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> We find anomalous gene trees on three-taxon rooted trees and on four-taxon unrooted trees.

**9. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> These anomalous trees do not exist under ILS only, but appear because of gene flow.

**10. [ezTree: an automated pipeline for identifying phylogenetic marker genes and inferring evolutionary relationships among uncultivated prokaryotic draft genomes](https://openalex.org/W2783749239)**

> RESULTS: A computational pipeline, ezTree, was developed to automatically identify single-copy marker genes for a group of genomes and build phylogenetic trees from the marker genes.

**11. [ezTree: an automated pipeline for identifying phylogenetic marker genes and inferring evolutionary relationships among uncultivated prokaryotic draft genomes](https://openalex.org/W2783749239)**

> Applying ezTree to genomes that were recently recovered from metagenomes also showed that ezTree can help elucidate taxonomic relationships among newly recovered genomes and existing ones.

**12. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).

**13. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> To address this issue, we focused on simple cases involving 3 species with a known phylogenetic tree.

**14. [Estimating Bayesian Phylogenetic Information Content](https://openalex.org/W2345412169)**

> Here we explore a Bayesian approach to information content estimation.

**15. [Estimating Bayesian Phylogenetic Information Content](https://openalex.org/W2345412169)**

> We focus on measuring information about tree topology using marginal posterior distributions of tree topologies.

**16. [NANUQ: a method for inferring species networks from gene trees under the coalescent model](https://openalex.org/W2945350688)**

> We propose a new algorithm for statistical inference of a level-1 species network under this model, from data consisting of gene tree topologies, and provide the theoretical justification for it.

**17. [Phytop: a tool for visualizing and recognizing signals of incomplete lineage sorting and hybridization using species trees output from ASTRAL](https://openalex.org/W4404580459)**

> By defining ILS and IH indices to quantify ILS and IH, this tool can detect the extent of ILS and IH among lineages with high reliability, and can visualize them based on the gene tree topology patterns constructed using ASTRAL.

**18. [Phytop: a tool for visualizing and recognizing signals of incomplete lineage sorting and hybridization using species trees output from ASTRAL](https://openalex.org/W4404580459)**

> Phytop is available at https://github.com/zhangrengang/phytop and is expected to contribute to the intuitive and convenient inference of genetic relationships among lineages in future research.

**19. [Adaptive RAxML-NG: Accelerating Phylogenetic Inference under Maximum Likelihood using Dataset Difficulty](https://openalex.org/W4387420599)**

> Easy multiple sequence alignments (MSAs) exhibit a single likelihood peak on their likelihood surface, associated with a single tree topology to which most, if not all, independent searches rapidly converge.

**20. [Adaptive RAxML-NG: Accelerating Phylogenetic Inference under Maximum Likelihood using Dataset Difficulty](https://openalex.org/W4387420599)**

> While the likelihood surface exhibits multiple locally optimal peaks in this case, a small proportion of them is significantly better.

**21. [The Impact of Cross-Species Gene Flow on Species Tree Estimation](https://openalex.org/W3001612159)**

> Several species tree estimation methods are examined, including the majority-vote method based on the most common gene tree topology (with either the true or reconstructed gene trees used), the UPGMA method based on the average sequence distances (or average coalescent times) between species, and the full-likelihood method based on multilocus sequence data.

**22. [Can We Identify Genes with Increased Phylogenetic Reliability?](https://openalex.org/W2162448519)**

> Topological heterogeneity among gene trees is widely observed in phylogenomic analyses and some of this variation is likely caused by systematic error in gene tree estimation.

**23. [Can We Identify Genes with Increased Phylogenetic Reliability?](https://openalex.org/W2162448519)**

> Our results suggest that filtering genes based on clock-likeness and PPES can yield a collection of genes with more reliable phylogenetic signal.
