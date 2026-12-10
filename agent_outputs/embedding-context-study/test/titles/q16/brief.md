# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“Methods: We simulated data from a defined "true tree" using a realistic evolutionary model.” [W2794335363](https://openalex.org/W2794335363)

“Results: We found that, as expected, maximum likelihood trees from good quality alignments were the most accurate, but also the most computationally intensive.” [W2794335363](https://openalex.org/W2794335363)

“Applying ezTree to genomes that were recently recovered from metagenomes also showed that ezTree can help elucidate taxonomic relationships among newly recovered genomes and existing ones.” [W2783749239](https://openalex.org/W2783749239)

“CONCLUSIONS: The development of ezTree can help scientists build reliable phylogenetic trees for uncultivated species retrieved from environmental samples.” [W2783749239](https://openalex.org/W2783749239)

“For example, several different fast programs have been developed in the very popular maximum likelihood framework, including RAxML/ExaML, PhyML, IQ-TREE, and FastTree.” [W2949367299](https://openalex.org/W2949367299)

## Research directions

Compare RAxML/ExaML with PhyML, measuring compare the likelihoods of different phylogenetic trees inferred from the same dataset, with RAxML/ExaML consistently achieving the best-obs. [W2940467071](https://openalex.org/W2940467071) [W2588835098](https://openalex.org/W2588835098)

Compare BEAST with Neighbor Joining, measuring compare the accuracy of BEAST in reconstructing phylogenetic relationships among uncultivated prokaryotic draft genomes with traditional phy. [W2903042012](https://openalex.org/W2903042012)

## Open questions

- What is the impact of gene flow on the accuracy of phylogenetic reconstruction methods?
- How do different alignment-free methods compare in terms of accuracy and efficiency for inferring phylogenetic trees from genome assemblies?

## Source excerpts

**1. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> Methods: We simulated data from a defined "true tree" using a realistic evolutionary model.

**2. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> Results: We found that, as expected, maximum likelihood trees from good quality alignments were the most accurate, but also the most computationally intensive.

**3. [19 Dubious Ways to Compute the Marginal Likelihood of a Phylogenetic Tree Topology](https://openalex.org/W2903042012)**

> We benchmark the speed and accuracy of 19 different methods to compute the marginal likelihood of phylogenetic topologies on a suite of real data sets under the JC69 model.

**4. [19 Dubious Ways to Compute the Marginal Likelihood of a Phylogenetic Tree Topology](https://openalex.org/W2903042012)**

> Our newly developed methods are orders of magnitude faster than standard approaches, and in some cases, their accuracy rivals the best established estimators.

**5. [Bayesian phylogenetic and phylodynamic data integration using BEAST 1.10](https://openalex.org/W2807308836)**

> BEAST unifies molecular phylogenetic reconstruction with complex discrete and continuous trait evolution, divergence-time dating, and coalescent demographic models in an efficient statistical inference engine using Markov chain Monte Carlo integration.

**6. [Estimating Bayesian Phylogenetic Information Content](https://openalex.org/W2345412169)**

> The entropy of the posterior distribution compared with the entropy of the prior distribution provides a natural way to measure information content.

**7. [Estimating Bayesian Phylogenetic Information Content](https://openalex.org/W2345412169)**

> Information in data discourages consideration of some hypotheses allowed by the prior, resulting in a posterior distribution that is more concentrated (has lower entropy) than the prior.

**8. [ezTree: an automated pipeline for identifying phylogenetic marker genes and inferring evolutionary relationships among uncultivated prokaryotic draft genomes](https://openalex.org/W2783749239)**

> Applying ezTree to genomes that were recently recovered from metagenomes also showed that ezTree can help elucidate taxonomic relationships among newly recovered genomes and existing ones.

**9. [ezTree: an automated pipeline for identifying phylogenetic marker genes and inferring evolutionary relationships among uncultivated prokaryotic draft genomes](https://openalex.org/W2783749239)**

> CONCLUSIONS: The development of ezTree can help scientists build reliable phylogenetic trees for uncultivated species retrieved from environmental samples.

**10. [Using the Free Program MEGA to Build Phylogenetic Trees from Molecular Data](https://openalex.org/W2512012506)**

> There are several options to choose from when building trees from molecular data in MEGA, but the most commonly used are neighbor joining and maximum likelihood, both of which give good estimates on the relationship between different molecular sequences.

**11. [Epidemic Reconstruction in a Phylogenetics Framework: Transmission Trees as Partitions of the Node Set](https://openalex.org/W2211601939)**

> Here, we contribute a new method that is simultaneously a phylogeny reconstruction method for isolates taken from an epidemic, and a procedure for transmission tree reconstruction.

**12. [Epidemic Reconstruction in a Phylogenetics Framework: Transmission Trees as Partitions of the Node Set](https://openalex.org/W2211601939)**

> We observe that, if one or more samples is taken from each host in an epidemic or outbreak and these are used to build a phylogeny, a transmission tree is equivalent to a partition of the set of nodes of this phylogeny, such that each partition element is a set of nodes that is connected in the full tree and contains all the tips corresponding to samples taken from one and only one host.

**13. [Evaluating Fast Maximum Likelihood-Based Phylogenetic Programs Using Empirical Phylogenomic Data Sets](https://openalex.org/W2949367299)**

> For example, several different fast programs have been developed in the very popular maximum likelihood framework, including RAxML/ExaML, PhyML, IQ-TREE, and FastTree.

**14. [Evaluating Fast Maximum Likelihood-Based Phylogenetic Programs Using Empirical Phylogenomic Data Sets](https://openalex.org/W2949367299)**

> For concatenation-based species tree inference, IQ-TREE consistently achieved the best-observed likelihoods for all data sets, and RAxML/ExaML was a close second.

**15. [Adaptive RAxML-NG: Accelerating Phylogenetic Inference under Maximum Likelihood using Dataset Difficulty](https://openalex.org/W4387420599)**

> Phylogenetic inferences under the maximum likelihood criterion deploy heuristic tree search strategies to explore the vast search space.

**16. [Adaptive RAxML-NG: Accelerating Phylogenetic Inference under Maximum Likelihood using Dataset Difficulty](https://openalex.org/W4387420599)**

> First, on easy datasets, searches converge rapidly and can hence be terminated at an earlier stage.

**17. [Phylogenomics of tubeworms (Siboglinidae, Annelida) and comparative performance of different reconstruction methods](https://openalex.org/W2489378519)**

> Every analysis conducted herein strongly supported Osedax being most closely related to the Vestimentifera and Sclerolinum clade, rather than Frenulata, as previously reported.

**18. [Phylogenomics of tubeworms (Siboglinidae, Annelida) and comparative performance of different reconstruction methods](https://openalex.org/W2489378519)**

> Importantly, unlike previous studies, the alternative hypothesis that frenulates and Osedax are sister groups to one another was explicitly rejected by an approximately unbiased (AU) test.

**19. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).

**20. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> This topology is corroborated by patterns of insertions for 4274 CR1 retroelements identified from multispecies whole-genome screening, and is robustly supported by phylogenomic subsampling analyses, with MP-EST demonstrating particularly consistent performance across subsampling replicates as compared to ASTRAL.

**21. [Efficient Inference of Recent and Ancestral Recombination within Bacterial Populations](https://openalex.org/W2588835098)**

> The algorithm detects both recent recombinations (affecting a few isolates) and ancestral recombinations between detected lineages (affecting entire lineages), thus providing insight into recombinations affecting deep branches of the phylogenetic tree.

**22. [Using RAxML to Infer Phylogenies](https://openalex.org/W1782752371)**

> Inference of phylogenetic trees under the maximum likelihood (ML) criterion represents a routine task in biological data analysis.

**23. [Using RAxML to Infer Phylogenies](https://openalex.org/W1782752371)**

> In this unit we describe how to plan analyses and use Randomized Accelerated Maximum Likelihood (RAxML) for phylogenetic inferences under ML, how to infer support values using the standard bootstrap procedure as well as other statistical measures, and how to conduct post-analyses on collections/sets of phylogenetic trees including statistical significance tests and consensus tree methods.

**24. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> Coalescent-based methods are now broadly used to infer evolutionary relationships between groups of organisms under the assumption that incomplete lineage sorting (ILS) is the only source of gene tree discordance.

**25. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> Gene flow violates the assumption that ILS is the sole source of gene tree conflict.

**26. [PhyKIT: a broadly applicable UNIX shell toolkit for processing and analyzing phylogenomic data](https://openalex.org/W3126870464)**

> To fill this gap, we introduce PhyKIT, a toolkit for the UNIX shell environment with 30 functions that process MSAs and trees, including but not limited to estimation of mutation rate, evaluation of sequence composition biases, calculation of the degree of violation of a molecular clock and collapsing bipartitions (internal branches) with low support.

**27. [PhyKIT: a broadly applicable UNIX shell toolkit for processing and analyzing phylogenomic data](https://openalex.org/W3126870464)**

> AVAILABILITY AND IMPLEMENTATION: PhyKIT is freely available on GitHub (https://github.com/JLSteenwyk/PhyKIT), PyPi (https://pypi.org/project/phykit/) and the Anaconda Cloud (https://anaconda.org/JLSteenwyk/phykit) under the MIT license with extensive documentation and user tutorials (https://jlsteenwyk.com/PhyKIT).

**28. [A fast alignment-free bioinformatics procedure to infer accurate distance-based phylogenetic trees from genome assemblies](https://openalex.org/W2953000767)**

> For each pair of genomes, a dissimilarity measure is first computed and next transformed to obtain an estimation of the number of substitution events that have occurred during their evolution.

**29. [A fast alignment-free bioinformatics procedure to infer accurate distance-based phylogenetic trees from genome assemblies](https://openalex.org/W2953000767)**

> These pairwise evolutionary distances are then used to infer a phylogenetic tree and assess a confidence support for each internal branch.

**30. [Accurate Inference of Tree Topologies from Multiple Sequence Alignments Using Deep Learning](https://openalex.org/W2973043487)**

> Both simulation and empirical studies have identified several "zones" of parameter space where accuracy of some methods can plummet, even for four-taxon trees.

**31. [Accurate Inference of Tree Topologies from Multiple Sequence Alignments Using Deep Learning](https://openalex.org/W2973043487)**

> We show that our approach is highly accurate on simulated data, often outperforming traditional methods, and is remarkably robust to bias-inducing regions of parameter space such as the Felsenstein zone and the Farris zone.

**32. [Quantifying MCMC Exploration of Phylogenetic Tree Space](https://openalex.org/W2163838873)**

> In this article, we investigate this problem on phylogenetic tree topologies with a metric that is especially well suited to the task: the subtree prune-and-regraft (SPR) metric.
