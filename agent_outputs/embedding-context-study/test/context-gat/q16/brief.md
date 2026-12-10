# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.” [W2338844082](https://openalex.org/W2338844082)

“A common heuristic is concatenation, which assumes that the evolutionary history of each gene tree is identical to the species tree.” [W2950847777](https://openalex.org/W2950847777)

“To enable accurate estimates of per-species substitution rates, we introduce species tree relaxed clocks, and show that StarBEAST2 is a more powerful and robust estimator of rate variation than concatenation.” [W2950847777](https://openalex.org/W2950847777)

“Concatenation approaches to tree inference assume that there is a single topology for the entire dataset, but different loci may have different evolutionary histories due to incomplete lineage sorting (ILS), introgression, and/or horizontal gene transfer; even single loci may not be treelike due to recombination.” [W4392351706](https://openalex.org/W4392351706)

“Simulations show that we can accurately recover the true model parameters, including branch lengths and tree weights for a given set of tree topologies, under a wide range of biologically realistic scenarios.” [W4392351706](https://openalex.org/W4392351706)

## Research directions

Compare Concatenation with Mixture models, measuring Accurate recovery of true model parameters including branch lengths and tree weights for a given set of tree topologies under biologically-​. [W4392351706](https://openalex.org/W4392351706)

Compare Full-likelihood method with Pseudolikelihood measure, measuring Evaluation and inference of networks using a pseudolikelihood measure. [W2952113249](https://openalex.org/W2952113249)

## Open questions

- What is the impact of incomplete lineage sorting on the accuracy of species tree estimation methods?
- How does the use of mixture models in phylogenetic inference compare to concatenation methods in terms of resolving gene tree discordance?

## Source excerpts

**1. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.

**2. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> Our approach connects to a generalization of the STAR method of Liu, Pearl, and Edwards, and a previous theoretical analysis of it.

**3. [Species Tree Estimation Using ASTRAL: How Many Genes Are Enough?](https://openalex.org/W2608378253)**

> One popular method for reconstructing species trees from unrooted gene tree topologies is ASTRAL.

**4. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> Phylogenetic analyses are increasingly being performed with data sets that incorporate hundreds of loci.

**5. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> Due to incomplete lineage sorting, hybridization, and horizontal gene transfer, the gene trees for these loci may often have topologies that differ from each other and from the species tree.

**6. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> A common heuristic is concatenation, which assumes that the evolutionary history of each gene tree is identical to the species tree.

**7. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> To enable accurate estimates of per-species substitution rates, we introduce species tree relaxed clocks, and show that StarBEAST2 is a more powerful and robust estimator of rate variation than concatenation.

**8. [PhyKIT: a broadly applicable UNIX shell toolkit for processing and analyzing phylogenomic data](https://openalex.org/W3126870464)**

> To fill this gap, we introduce PhyKIT, a toolkit for the UNIX shell environment with 30 functions that process MSAs and trees, including but not limited to estimation of mutation rate, evaluation of sequence composition biases, calculation of the degree of violation of a molecular clock and collapsing bipartitions (internal branches) with low support.

**9. [PhyKIT: a broadly applicable UNIX shell toolkit for processing and analyzing phylogenomic data](https://openalex.org/W3126870464)**

> AVAILABILITY AND IMPLEMENTATION: PhyKIT is freely available on GitHub (https://github.com/JLSteenwyk/PhyKIT), PyPi (https://pypi.org/project/phykit/) and the Anaconda Cloud (https://anaconda.org/JLSteenwyk/phykit) under the MIT license with extensive documentation and user tutorials (https://jlsteenwyk.com/PhyKIT).

**10. [MAST: Phylogenetic Inference with Mixtures Across Sites and Trees](https://openalex.org/W4392351706)**

> Concatenation approaches to tree inference assume that there is a single topology for the entire dataset, but different loci may have different evolutionary histories due to incomplete lineage sorting (ILS), introgression, and/or horizontal gene transfer; even single loci may not be treelike due to recombination.

**11. [MAST: Phylogenetic Inference with Mixtures Across Sites and Trees](https://openalex.org/W4392351706)**

> Simulations show that we can accurately recover the true model parameters, including branch lengths and tree weights for a given set of tree topologies, under a wide range of biologically realistic scenarios.

**12. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> Coalescent-based methods are now broadly used to infer evolutionary relationships between groups of organisms under the assumption that incomplete lineage sorting (ILS) is the only source of gene tree discordance.

**13. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> Gene flow violates the assumption that ILS is the sole source of gene tree conflict.

**14. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> Resolving palaeognath phylogenetic relationships has historically proved difficult, and short internal branches separating major palaeognath lineages in previous molecular phylogenies suggest that extensive incomplete lineage sorting (ILS) might have accompanied a rapid ancient divergence.

**15. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> Distributions of empirical gene trees confirm that the most common gene tree topology for each marker type differs from the species tree, signifying the existence of an empirical anomaly zone in palaeognaths.

**16. [Phylogenetic Trees and Networks Can Serve as Powerful and Complementary Approaches for Analysis of Genomic Data](https://openalex.org/W2969621323)**

> In systematics and phylogenetics, the thousands of loci that are now being sequenced can be analyzed under the multispecies coalescent model (MSC) to explicitly account for gene tree discordance due to incomplete lineage sorting (ILS).

**17. [The Impact of Cross-Species Gene Flow on Species Tree Estimation](https://openalex.org/W3001612159)**

> Several species tree estimation methods are examined, including the majority-vote method based on the most common gene tree topology (with either the true or reconstructed gene trees used), the UPGMA method based on the average sequence distances (or average coalescent times) between species, and the full-likelihood method based on multilocus sequence data.

**18. [Inferring Phylogenetic Networks with Maximum Pseudolikelihood under Incomplete Lineage Sorting](https://openalex.org/W2246743204)**

> Our model accounts for incomplete lineage sorting through the coalescent model, and for horizontal inheritance of genes through reticulation nodes in the network.

**19. [Phytop: a tool for visualizing and recognizing signals of incomplete lineage sorting and hybridization using species trees output from ASTRAL](https://openalex.org/W4404580459)**

> By defining ILS and IH indices to quantify ILS and IH, this tool can detect the extent of ILS and IH among lineages with high reliability, and can visualize them based on the gene tree topology patterns constructed using ASTRAL.

**20. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> Our findings suggest that heuristic approaches relying on site-pattern counts or gene-tree topologies struggle to differentiate ghost introgression from introgression between sampled non-sister species, frequently leading to incorrect identification of donor and recipient species.

**21. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> The full-likelihood method BPP uses multilocus sequence alignments directly-hence taking into account both gene-tree topologies and branch lengths, by contrast, is capable of detecting ghost introgression in phylogenomic datasets.

**22. [Inferring Phylogenetic Networks Using PhyloNet](https://openalex.org/W2952113249)**

> The software package now includes a wide array of methods for inferring phylogenetic networks from data sets of unlinked loci while accounting for both reticulation (e.g., hybridization) and incomplete lineage sorting.

**23. [Inferring Phylogenetic Networks Using PhyloNet](https://openalex.org/W2952113249)**

> As computing the likelihood of a phylogenetic network is computationally hard, PhyloNet allows for evaluation and inference of networks using a pseudolikelihood measure.
