# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“Methods: We simulated data from a defined "true tree" using a realistic evolutionary model.” [W2794335363](https://openalex.org/W2794335363)

“Results: We found that, as expected, maximum likelihood trees from good quality alignments were the most accurate, but also the most computationally intensive.” [W2794335363](https://openalex.org/W2794335363)

“Both simulation and empirical studies have identified several "zones" of parameter space where accuracy of some methods can plummet, even for four-taxon trees.” [W2973043487](https://openalex.org/W2973043487)

“We show that our approach is highly accurate on simulated data, often outperforming traditional methods, and is remarkably robust to bias-inducing regions of parameter space such as the Felsenstein zone and the Farris zone.” [W2973043487](https://openalex.org/W2973043487)

“We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).” [W2940467071](https://openalex.org/W2940467071)

## Research directions

Compare Muscle5 with other alignment ensembles, measuring resolution of phylogenetic topologies with low bootstrap support. [W4309191898](https://openalex.org/W4309191898)

Compare RAxML/ExaML with PhyML, measuring likelihood of phylogenetic topologies. [W3126870464](https://openalex.org/W3126870464) [W2950847777](https://openalex.org/W2950847777)

## Open questions

- What is the impact of model violations on the accuracy of phylogenetic tree inference?
- How do different alignment methods affect the reliability of phylogenetic signal in genes?

## Source excerpts

**1. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> Methods: We simulated data from a defined "true tree" using a realistic evolutionary model.

**2. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> Results: We found that, as expected, maximum likelihood trees from good quality alignments were the most accurate, but also the most computationally intensive.

**3. [Using the Free Program MEGA to Build Phylogenetic Trees from Molecular Data](https://openalex.org/W2512012506)**

> There are several options to choose from when building trees from molecular data in MEGA, but the most commonly used are neighbor joining and maximum likelihood, both of which give good estimates on the relationship between different molecular sequences.

**4. [Accurate Inference of Tree Topologies from Multiple Sequence Alignments Using Deep Learning](https://openalex.org/W2973043487)**

> Both simulation and empirical studies have identified several "zones" of parameter space where accuracy of some methods can plummet, even for four-taxon trees.

**5. [Accurate Inference of Tree Topologies from Multiple Sequence Alignments Using Deep Learning](https://openalex.org/W2973043487)**

> We show that our approach is highly accurate on simulated data, often outperforming traditional methods, and is remarkably robust to bias-inducing regions of parameter space such as the Felsenstein zone and the Farris zone.

**6. [19 Dubious Ways to Compute the Marginal Likelihood of a Phylogenetic Tree Topology](https://openalex.org/W2903042012)**

> We benchmark the speed and accuracy of 19 different methods to compute the marginal likelihood of phylogenetic topologies on a suite of real data sets under the JC69 model.

**7. [19 Dubious Ways to Compute the Marginal Likelihood of a Phylogenetic Tree Topology](https://openalex.org/W2903042012)**

> Altogether, our results show that the accuracy of these methods varies widely, and that accuracy does not necessarily correlate with computational burden.

**8. [Muscle5: High-accuracy alignment ensembles enable unbiased assessments of sequence homology and phylogeny](https://openalex.org/W4309191898)**

> I describe Muscle5, a novel algorithm which constructs an ensemble of high-accuracy alignment with diverse biases by perturbing a hidden Markov model and permuting its guide tree.

**9. [Muscle5: High-accuracy alignment ensembles enable unbiased assessments of sequence homology and phylogeny](https://openalex.org/W4309191898)**

> Applied to phylogenetic tree estimation, I show that ensembles can confidently resolve topologies with low bootstrap according to standard methods, and conversely that some topologies with high bootstraps are incorrect.

**10. [Evaluating Fast Maximum Likelihood-Based Phylogenetic Programs Using Empirical Phylogenomic Data Sets](https://openalex.org/W2949367299)**

> For example, several different fast programs have been developed in the very popular maximum likelihood framework, including RAxML/ExaML, PhyML, IQ-TREE, and FastTree.

**11. [Evaluating Fast Maximum Likelihood-Based Phylogenetic Programs Using Empirical Phylogenomic Data Sets](https://openalex.org/W2949367299)**

> For concatenation-based species tree inference, IQ-TREE consistently achieved the best-observed likelihoods for all data sets, and RAxML/ExaML was a close second.

**12. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> We recover a fully resolved topology placing rheas as the sister to kiwi and emu + cassowary that is congruent across marker types for two species tree methods (MP-EST and ASTRAL-II).

**13. [Whole-Genome Analyses Resolve the Phylogeny of Flightless Birds (Palaeognathae) in the Presence of an Empirical Anomaly Zone](https://openalex.org/W2940467071)**

> This topology is corroborated by patterns of insertions for 4274 CR1 retroelements identified from multispecies whole-genome screening, and is robustly supported by phylogenomic subsampling analyses, with MP-EST demonstrating particularly consistent performance across subsampling replicates as compared to ASTRAL.

**14. [Estimating Bayesian Phylogenetic Information Content](https://openalex.org/W2345412169)**

> We show that both the accuracy and the computational efficiency of topological information content estimation improve with use of the conditional clade distribution, which also allows topological information content to be partitioned by clade.

**15. [Adaptive RAxML-NG: Accelerating Phylogenetic Inference under Maximum Likelihood using Dataset Difficulty](https://openalex.org/W4387420599)**

> While the likelihood surface exhibits multiple locally optimal peaks in this case, a small proportion of them is significantly better.

**16. [The Prevalence and Impact of Model Violations in Phylogenetic Analysis](https://openalex.org/W2974587813)**

> We show that roughly one-quarter of all the partitions we analyzed (23.5%) reject the SRH assumptions, and that for 25% of data sets, tree topologies inferred from all partitions differ significantly from topologies inferred using the subset of partitions that do not reject the SRH assumptions.

**17. [The Prevalence and Impact of Model Violations in Phylogenetic Analysis](https://openalex.org/W2974587813)**

> This proportion increases when comparing trees inferred using the subset of partitions that rejects the SRH assumptions, to those inferred from partitions that do not reject the SRH assumptions.

**18. [PhyKIT: a broadly applicable UNIX shell toolkit for processing and analyzing phylogenomic data](https://openalex.org/W3126870464)**

> To fill this gap, we introduce PhyKIT, a toolkit for the UNIX shell environment with 30 functions that process MSAs and trees, including but not limited to estimation of mutation rate, evaluation of sequence composition biases, calculation of the degree of violation of a molecular clock and collapsing bipartitions (internal branches) with low support.

**19. [PhyKIT: a broadly applicable UNIX shell toolkit for processing and analyzing phylogenomic data](https://openalex.org/W3126870464)**

> AVAILABILITY AND IMPLEMENTATION: PhyKIT is freely available on GitHub (https://github.com/JLSteenwyk/PhyKIT), PyPi (https://pypi.org/project/phykit/) and the Anaconda Cloud (https://anaconda.org/JLSteenwyk/phykit) under the MIT license with extensive documentation and user tutorials (https://jlsteenwyk.com/PhyKIT).

**20. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> A common heuristic is concatenation, which assumes that the evolutionary history of each gene tree is identical to the species tree.

**21. [StarBEAST2 Brings Faster Species Tree Inference and Accurate Estimates of Substitution Rates](https://openalex.org/W2950847777)**

> This is an inconsistent estimator of species tree topology, a worse estimator of divergence times, and induces spurious substitution rate variation when incomplete lineage sorting is present.

**22. [Phylogenomic comparative methods: Accurate evolutionary inferences in the presence of gene tree discordance](https://openalex.org/W4377292785)**

> Phylogenetic comparative methods have long been a mainstay of evolutionary biology, allowing for the study of trait evolution across species while accounting for their common ancestry.

**23. [Phylogenomic comparative methods: Accurate evolutionary inferences in the presence of gene tree discordance](https://openalex.org/W4377292785)**

> The application of standard comparative methods to species histories containing discordance leads to incorrect inferences about the timing, direction, and rate of evolution.

**24. [Can We Identify Genes with Increased Phylogenetic Reliability?](https://openalex.org/W2162448519)**

> Our results suggest that filtering genes based on clock-likeness and PPES can yield a collection of genes with more reliable phylogenetic signal.

**25. [Can We Identify Genes with Increased Phylogenetic Reliability?](https://openalex.org/W2162448519)**

> For the two exemplar data sets we explored, from yeast and amniotes, clock-likeness and PPES outperformed rate-based filtering in both congruence and reliability.
