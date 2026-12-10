# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“Methods: We simulated data from a defined "true tree" using a realistic evolutionary model.” [W2794335363](https://openalex.org/W2794335363)

“Results: We found that, as expected, maximum likelihood trees from good quality alignments were the most accurate, but also the most computationally intensive.” [W2794335363](https://openalex.org/W2794335363)

“In systematics and phylogenetics, the thousands of loci that are now being sequenced can be analyzed under the multispecies coalescent model (MSC) to explicitly account for gene tree discordance due to incomplete lineage sorting (ILS).” [W2969621323](https://openalex.org/W2969621323)

“Explicit phylogenetic network methods have emerged, which can simultaneously account for ILS and gene flow by representing evolutionary history as a directed acyclic graph.” [W2969621323](https://openalex.org/W2969621323)

“Concatenation approaches to tree inference assume that there is a single topology for the entire dataset, but different loci may have different evolutionary histories due to incomplete lineage sorting (ILS), introgression, and/or horizontal gene transfer; even single loci may not be treelike due to recombination.” [W4392351706](https://openalex.org/W4392351706)

## Research directions

Compare Concatenation approaches with Quartet methods, measuring Accuracy of species tree topology estimation. [W4392351706](https://openalex.org/W4392351706)

Compare Maximum Likelihood with Neighbor Joining, measuring Computational efficiency. [W2794335363](https://openalex.org/W2794335363)

## Open questions

- What is the impact of incomplete lineage sorting on the accuracy of species tree topology estimation using maximum likelihood methods?
- How does the use of gene flow affect the accuracy of species tree topology estimation compared to methods that assume ILS as the sole source of gene tree discordance?

## Source excerpts

**1. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> Methods: We simulated data from a defined "true tree" using a realistic evolutionary model.

**2. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> Results: We found that, as expected, maximum likelihood trees from good quality alignments were the most accurate, but also the most computationally intensive.

**3. [Using the Free Program MEGA to Build Phylogenetic Trees from Molecular Data](https://openalex.org/W2512012506)**

> There are several options to choose from when building trees from molecular data in MEGA, but the most commonly used are neighbor joining and maximum likelihood, both of which give good estimates on the relationship between different molecular sequences.

**4. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> Coalescent-based methods are now broadly used to infer evolutionary relationships between groups of organisms under the assumption that incomplete lineage sorting (ILS) is the only source of gene tree discordance.

**5. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> Gene flow violates the assumption that ILS is the sole source of gene tree conflict.

**6. [Inferring Phylogenetic Networks with Maximum Pseudolikelihood under Incomplete Lineage Sorting](https://openalex.org/W2246743204)**

> Our model accounts for incomplete lineage sorting through the coalescent model, and for horizontal inheritance of genes through reticulation nodes in the network.

**7. [Inferring Phylogenetic Networks with Maximum Pseudolikelihood under Incomplete Lineage Sorting](https://openalex.org/W2246743204)**

> Computation of the pseudolikelihood is fast and simple, and it avoids the burdensome calculation of the full likelihood which can be intractable with many species.

**8. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> Due to incomplete lineage sorting, hybridization, and horizontal gene transfer, the gene trees for these loci may often have topologies that differ from each other and from the species tree.

**9. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> The effect of these topological incongruences on divergence time estimation has not been fully investigated.

**10. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.

**11. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> We further show utilizes only the distribution of splits in the gene trees, and not their individual topologies.

**12. [Phylogenetic Trees and Networks Can Serve as Powerful and Complementary Approaches for Analysis of Genomic Data](https://openalex.org/W2969621323)**

> In systematics and phylogenetics, the thousands of loci that are now being sequenced can be analyzed under the multispecies coalescent model (MSC) to explicitly account for gene tree discordance due to incomplete lineage sorting (ILS).

**13. [Phylogenetic Trees and Networks Can Serve as Powerful and Complementary Approaches for Analysis of Genomic Data](https://openalex.org/W2969621323)**

> Explicit phylogenetic network methods have emerged, which can simultaneously account for ILS and gene flow by representing evolutionary history as a directed acyclic graph.

**14. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> This is an inconsistent estimator of species tree topology, a worse estimator of divergence times, and induces spurious substitution rate variation when incomplete lineage sorting is present.

**15. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> To enable accurate estimates of per-species substitution rates, we introduce species tree relaxed clocks, and show that StarBEAST2 is a more powerful and robust estimator of rate variation than concatenation.

**16. [MSCquartets 1.0: quartet methods for species trees and networks under the multispecies coalescent model in R](https://openalex.org/W3092125241)**

> Input for these analyses are collections of metric or topological locus trees which are then summarized by the quartets displayed on them.

**17. [MSCquartets 1.0: quartet methods for species trees and networks under the multispecies coalescent model in R](https://openalex.org/W3092125241)**

> The package implements the QDC and WQDC algorithms for topological and metric species tree inference, and the NANUQ algorithm for level-1 topological species network inference, all of which give statistically consistent estimators under the model.

**18. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> Resolving palaeognath phylogenetic relationships has historically proved difficult, and short internal branches separating major palaeognath lineages in previous molecular phylogenies suggest that extensive incomplete lineage sorting (ILS) might have accompanied a rapid ancient divergence.

**19. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> This topology is corroborated by patterns of insertions for 4274 CR1 retroelements identified from multispecies whole-genome screening, and is robustly supported by phylogenomic subsampling analyses, with MP-EST demonstrating particularly consistent performance across subsampling replicates as compared to ASTRAL.

**20. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> Our findings suggest that heuristic approaches relying on site-pattern counts or gene-tree topologies struggle to differentiate ghost introgression from introgression between sampled non-sister species, frequently leading to incorrect identification of donor and recipient species.

**21. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> The full-likelihood method BPP uses multilocus sequence alignments directly-hence taking into account both gene-tree topologies and branch lengths, by contrast, is capable of detecting ghost introgression in phylogenomic datasets.

**22. [MAST: Phylogenetic Inference with Mixtures Across Sites and Trees](https://openalex.org/W4392351706)**

> Concatenation approaches to tree inference assume that there is a single topology for the entire dataset, but different loci may have different evolutionary histories due to incomplete lineage sorting (ILS), introgression, and/or horizontal gene transfer; even single loci may not be treelike due to recombination.

**23. [MAST: Phylogenetic Inference with Mixtures Across Sites and Trees](https://openalex.org/W4392351706)**

> The MAST model allows each tree to have its own weight, topology, branch lengths, substitution model, nucleotide or amino acid frequencies, and model of rate heterogeneity across sites.

**24. [Species Tree Estimation Using ASTRAL: How Many Genes Are Enough?](https://openalex.org/W2608378253)**

> Species tree reconstruction from genomic data is increasingly performed using methods that account for sources of gene tree discordance such as incomplete lineage sorting.

**25. [Phytop: a tool for visualizing and recognizing signals of incomplete lineage sorting and hybridization using species trees output from ASTRAL](https://openalex.org/W4404580459)**

> By defining ILS and IH indices to quantify ILS and IH, this tool can detect the extent of ILS and IH among lineages with high reliability, and can visualize them based on the gene tree topology patterns constructed using ASTRAL.

**26. [Phytop: a tool for visualizing and recognizing signals of incomplete lineage sorting and hybridization using species trees output from ASTRAL](https://openalex.org/W4404580459)**

> We tested Phytop extensively using both simulated and real data, and found that it enables users to quickly and conveniently estimate the extent of ILS and IH, thus clarifying the phylogenetic uncertainty.

**27. [Phylogenomic branch length estimation using quartets](https://openalex.org/W4382632033)**

> Modern phylogenomic analyses often use methods that account for the heterogeneity of evolutionary histories across the genome due to processes such as incomplete lineage sorting.

**28. [Phylogenomic branch length estimation using quartets](https://openalex.org/W4382632033)**

> However, these methods typically do not generate branch lengths in units that are usable by downstream applications, forcing phylogenomic analyses to resort to alternative shortcuts such as estimating branch lengths by concatenating gene alignments into a supermatrix.
