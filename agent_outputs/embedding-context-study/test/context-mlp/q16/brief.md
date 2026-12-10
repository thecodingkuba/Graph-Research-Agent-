# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“Methods: We simulated data from a defined "true tree" using a realistic evolutionary model.” [W2794335363](https://openalex.org/W2794335363)

“Results: We found that, as expected, maximum likelihood trees from good quality alignments were the most accurate, but also the most computationally intensive.” [W2794335363](https://openalex.org/W2794335363)

“To make use of this information, we introduce and implement an adaptive tree search heuristic in RAxML-NG, which modifies the thoroughness of the tree search strategy as a function of the predicted difficulty.” [W4387420599](https://openalex.org/W4387420599)

“While the likelihood surface exhibits multiple locally optimal peaks in this case, a small proportion of them is significantly better.” [W4387420599](https://openalex.org/W4387420599)

“Inference of phylogenetic trees under the maximum likelihood (ML) criterion represents a routine task in biological data analysis.” [W1782752371](https://openalex.org/W1782752371)

## Research directions

Compare RAxML-NG with standard RAxML, measuring infer more accurate phylogenetic trees faster and with higher likelihoods. [W2489378519](https://openalex.org/W2489378519) [W2973043487](https://openalex.org/W2973043487)

Compare Muscle5 with standard alignment methods, measuring generate more accurate alignment ensembles. [W4309191898](https://openalex.org/W4309191898)

## Open questions

- What is the impact of using nonreversible models on the accuracy of root placement in phylogenetic trees?
- How do different methods of phylogenetic tree inference perform under varying levels of missing data and taxa susceptibility to long branch attraction?

## Source excerpts

**1. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> Methods: We simulated data from a defined "true tree" using a realistic evolutionary model.

**2. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> Results: We found that, as expected, maximum likelihood trees from good quality alignments were the most accurate, but also the most computationally intensive.

**3. [Using the Free Program MEGA to Build Phylogenetic Trees from Molecular Data](https://openalex.org/W2512012506)**

> There are several options to choose from when building trees from molecular data in MEGA, but the most commonly used are neighbor joining and maximum likelihood, both of which give good estimates on the relationship between different molecular sequences.

**4. [19 Dubious Ways to Compute the Marginal Likelihood of a Phylogenetic Tree Topology](https://openalex.org/W2903042012)**

> We benchmark the speed and accuracy of 19 different methods to compute the marginal likelihood of phylogenetic topologies on a suite of real data sets under the JC69 model.

**5. [19 Dubious Ways to Compute the Marginal Likelihood of a Phylogenetic Tree Topology](https://openalex.org/W2903042012)**

> Our newly developed methods are orders of magnitude faster than standard approaches, and in some cases, their accuracy rivals the best established estimators.

**6. [A fast alignment-free bioinformatics procedure to infer accurate distance-based phylogenetic trees from genome assemblies](https://openalex.org/W2953000767)**

> For each pair of genomes, a dissimilarity measure is first computed and next transformed to obtain an estimation of the number of substitution events that have occurred during their evolution.

**7. [A fast alignment-free bioinformatics procedure to infer accurate distance-based phylogenetic trees from genome assemblies](https://openalex.org/W2953000767)**

> These pairwise evolutionary distances are then used to infer a phylogenetic tree and assess a confidence support for each internal branch.

**8. [Confidence Sets for Phylogenetic Trees](https://openalex.org/W2506908562)**

> Inferring evolutionary histories (phylogenetic trees) has important applications in biology, criminology, and public health.

**9. [Confidence Sets for Phylogenetic Trees](https://openalex.org/W2506908562)**

> We draw on block replicates to improve testing, identifying the best supported most recent ancestor of the Zika virus, and formally testing the hypothesis that a Floridian dentist with AIDS infected two of his patients with HIV.

**10. [Evaluating Fast Maximum Likelihood-Based Phylogenetic Programs Using Empirical Phylogenomic Data Sets](https://openalex.org/W2949367299)**

> For example, several different fast programs have been developed in the very popular maximum likelihood framework, including RAxML/ExaML, PhyML, IQ-TREE, and FastTree.

**11. [Evaluating Fast Maximum Likelihood-Based Phylogenetic Programs Using Empirical Phylogenomic Data Sets](https://openalex.org/W2949367299)**

> For concatenation-based species tree inference, IQ-TREE consistently achieved the best-observed likelihoods for all data sets, and RAxML/ExaML was a close second.

**12. [ezTree: an automated pipeline for identifying phylogenetic marker genes and inferring evolutionary relationships among uncultivated prokaryotic draft genomes](https://openalex.org/W2783749239)**

> Using single-copy marker genes to build genome trees has become increasingly popular for uncultivated species.

**13. [ezTree: an automated pipeline for identifying phylogenetic marker genes and inferring evolutionary relationships among uncultivated prokaryotic draft genomes](https://openalex.org/W2783749239)**

> RESULTS: A computational pipeline, ezTree, was developed to automatically identify single-copy marker genes for a group of genomes and build phylogenetic trees from the marker genes.

**14. [A Metric on Phylogenetic Tree Shapes](https://openalex.org/W2763425794)**

> We present a full characterization of the shapes of rooted branching trees in a form that lends itself to natural tree comparisons.

**15. [A Metric on Phylogenetic Tree Shapes](https://openalex.org/W2763425794)**

> We use this characterization to define a metric, in the sense of a true distance function, on tree shapes.

**16. [Adaptive RAxML-NG: Accelerating Phylogenetic Inference under Maximum Likelihood using Dataset Difficulty](https://openalex.org/W4387420599)**

> To make use of this information, we introduce and implement an adaptive tree search heuristic in RAxML-NG, which modifies the thoroughness of the tree search strategy as a function of the predicted difficulty.

**17. [Adaptive RAxML-NG: Accelerating Phylogenetic Inference under Maximum Likelihood using Dataset Difficulty](https://openalex.org/W4387420599)**

> While the likelihood surface exhibits multiple locally optimal peaks in this case, a small proportion of them is significantly better.

**18. [The Prevalence and Impact of Model Violations in Phylogenetic Analysis](https://openalex.org/W2974587813)**

> We show that roughly one-quarter of all the partitions we analyzed (23.5%) reject the SRH assumptions, and that for 25% of data sets, tree topologies inferred from all partitions differ significantly from topologies inferred using the subset of partitions that do not reject the SRH assumptions.

**19. [The Prevalence and Impact of Model Violations in Phylogenetic Analysis](https://openalex.org/W2974587813)**

> This proportion increases when comparing trees inferred using the subset of partitions that rejects the SRH assumptions, to those inferred from partitions that do not reject the SRH assumptions.

**20. [Muscle5: High-accuracy alignment ensembles enable unbiased assessments of sequence homology and phylogeny](https://openalex.org/W4309191898)**

> I describe Muscle5, a novel algorithm which constructs an ensemble of high-accuracy alignment with diverse biases by perturbing a hidden Markov model and permuting its guide tree.

**21. [Muscle5: High-accuracy alignment ensembles enable unbiased assessments of sequence homology and phylogeny](https://openalex.org/W4309191898)**

> Confidence in an inference is assessed as the fraction of the ensemble which supports it.

**22. [Using RAxML to Infer Phylogenies](https://openalex.org/W1782752371)**

> Inference of phylogenetic trees under the maximum likelihood (ML) criterion represents a routine task in biological data analysis.

**23. [Using RAxML to Infer Phylogenies](https://openalex.org/W1782752371)**

> In this unit we describe how to plan analyses and use Randomized Accelerated Maximum Likelihood (RAxML) for phylogenetic inferences under ML, how to infer support values using the standard bootstrap procedure as well as other statistical measures, and how to conduct post-analyses on collections/sets of phylogenetic trees including statistical significance tests and consensus tree methods.

**24. [Estimating Bayesian Phylogenetic Information Content](https://openalex.org/W2345412169)**

> The entropy of the posterior distribution compared with the entropy of the prior distribution provides a natural way to measure information content.

**25. [Estimating Bayesian Phylogenetic Information Content](https://openalex.org/W2345412169)**

> Information in data discourages consideration of some hypotheses allowed by the prior, resulting in a posterior distribution that is more concentrated (has lower entropy) than the prior.

**26. [Phylogenomics of tubeworms (Siboglinidae, Annelida) and comparative performance of different reconstruction methods](https://openalex.org/W2489378519)**

> Furthermore, although different methods showed largely congruent results, we found that a supermatrix method using data partitioning with site‐homogenous models potentially outperformed a supermatrix method using the CAT‐GTR model and multispecies‐coalescent approaches when the amount of missing data varies in a data set and when taxa susceptible to LBA are included in the analyses.

**27. [Accurate Inference of Tree Topologies from Multiple Sequence Alignments Using Deep Learning](https://openalex.org/W2973043487)**

> Both simulation and empirical studies have identified several "zones" of parameter space where accuracy of some methods can plummet, even for four-taxon trees.

**28. [Accurate Inference of Tree Topologies from Multiple Sequence Alignments Using Deep Learning](https://openalex.org/W2973043487)**

> Recently, deep learning techniques have made inroads on a number of both new and longstanding problems in biological research.

**29. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> This is an inconsistent estimator of species tree topology, a worse estimator of divergence times, and induces spurious substitution rate variation when incomplete lineage sorting is present.

**30. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> To enable accurate estimates of per-species substitution rates, we introduce species tree relaxed clocks, and show that StarBEAST2 is a more powerful and robust estimator of rate variation than concatenation.

**31. [GHOST: Recovering Historical Signal from Heterotachously Evolved Sequence Alignments](https://openalex.org/W2966384155)**

> Molecular sequence data that have evolved under the influence of heterotachous evolutionary processes are known to mislead phylogenetic inference.

**32. [GHOST: Recovering Historical Signal from Heterotachously Evolved Sequence Alignments](https://openalex.org/W2966384155)**

> We introduce the General Heterogeneous evolution On a Single Topology (GHOST) model of sequence evolution, implemented under a maximum-likelihood framework in the phylogenetic program IQ-TREE (http://www.iqtree.org).

**33. [Bayesian phylogenetic and phylodynamic data integration using BEAST 1.10](https://openalex.org/W2807308836)**

> BEAST unifies molecular phylogenetic reconstruction with complex discrete and continuous trait evolution, divergence-time dating, and coalescent demographic models in an efficient statistical inference engine using Markov chain Monte Carlo integration.

**34. [Bayesian phylogenetic and phylodynamic data integration using BEAST 1.10](https://openalex.org/W2807308836)**

> The Bayesian Evolutionary Analysis by Sampling Trees (BEAST) software package has become a primary tool for Bayesian phylogenetic and phylodynamic inference from genetic sequence data.

**35. [Phylogenetic Trees and Networks Can Serve as Powerful and Complementary Approaches for Analysis of Genomic Data](https://openalex.org/W2969621323)**

> However, the MSC assumes no gene flow post divergence, calling for additional methods that can accommodate this limitation.

**36. [Phylogenetic Trees and Networks Can Serve as Powerful and Complementary Approaches for Analysis of Genomic Data](https://openalex.org/W2969621323)**

> Explicit phylogenetic network methods have emerged, which can simultaneously account for ILS and gene flow by representing evolutionary history as a directed acyclic graph.

**37. [Assessing Confidence in Root Placement on Phylogenies: An Empirical Study Using Nonreversible Models for Mammals](https://openalex.org/W3188615782)**

> Using time-reversible Markov models is a very common practice in phylogenetic analysis, because although we expect many of their assumptions to be violated by empirical data, they provide high computational efficiency.

**38. [Assessing Confidence in Root Placement on Phylogenies: An Empirical Study Using Nonreversible Models for Mammals](https://openalex.org/W3188615782)**

> In this study, we investigate the utility of nonreversible models to root empirical phylogenies and introduce a new bootstrap measure, the rootstrap, which provides information on the statistical support for any given root position.
