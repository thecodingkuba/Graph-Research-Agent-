# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“There are several options to choose from when building trees from molecular data in MEGA, but the most commonly used are neighbor joining and maximum likelihood, both of which give good estimates on the relationship between different molecular sequences.” [W2512012506](https://openalex.org/W2512012506)

“We benchmark the speed and accuracy of 19 different methods to compute the marginal likelihood of phylogenetic topologies on a suite of real data sets under the JC69 model.” [W2903042012](https://openalex.org/W2903042012)

“Our newly developed methods are orders of magnitude faster than standard approaches, and in some cases, their accuracy rivals the best established estimators.” [W2903042012](https://openalex.org/W2903042012)

“Our approach connects to a generalization of the STAR method of Liu, Pearl, and Edwards, and a previous theoretical analysis of it.” [W2338844082](https://openalex.org/W2338844082)

“The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.” [W2338844082](https://openalex.org/W2338844082)

## Research directions

Compare GeneRax with species-tree-aware methods, measuring accuracy of inferred phylogenetic trees for multiple gene families, directly from the per-gene sequence alignments and a rooted, yet undated. [W3032933344](https://openalex.org/W3032933344)

Compare Deep Learning with traditional methods, measuring accuracy of inferred phylogenetic tree topologies. [W4404580459](https://openalex.org/W4404580459) [W2969621323](https://openalex.org/W2969621323)

## Open questions

- What are the limitations of using species-tree-aware methods in the presence of gene flow?
- How does the full-likelihood method BPP compare to other methods in detecting ghost introgression?

## Source excerpts

**1. [Using the Free Program MEGA to Build Phylogenetic Trees from Molecular Data](https://openalex.org/W2512012506)**

> There are several options to choose from when building trees from molecular data in MEGA, but the most commonly used are neighbor joining and maximum likelihood, both of which give good estimates on the relationship between different molecular sequences.

**2. [PhyKIT: a broadly applicable UNIX shell toolkit for processing and analyzing phylogenomic data](https://openalex.org/W3126870464)**

> To fill this gap, we introduce PhyKIT, a toolkit for the UNIX shell environment with 30 functions that process MSAs and trees, including but not limited to estimation of mutation rate, evaluation of sequence composition biases, calculation of the degree of violation of a molecular clock and collapsing bipartitions (internal branches) with low support.

**3. [Confidence Sets for Phylogenetic Trees](https://openalex.org/W2506908562)**

> However, phylogenetic trees are complex mathematical objects that reside in a non-Euclidean space, which complicates their analysis.

**4. [GeneRax: A Tool for Species-Tree-Aware Maximum Likelihood-Based Gene Family Tree Inference under Gene Duplication, Transfer, and Loss](https://openalex.org/W3032933344)**

> To overcome these challenges, species-tree-aware methods also leverage information from a putative species tree.

**5. [GeneRax: A Tool for Species-Tree-Aware Maximum Likelihood-Based Gene Family Tree Inference under Gene Duplication, Transfer, and Loss](https://openalex.org/W3032933344)**

> GeneRax can infer rooted phylogenetic trees for multiple gene families, directly from the per-gene sequence alignments and a rooted, yet undated, species tree.

**6. [19 Dubious Ways to Compute the Marginal Likelihood of a Phylogenetic Tree Topology](https://openalex.org/W2903042012)**

> We benchmark the speed and accuracy of 19 different methods to compute the marginal likelihood of phylogenetic topologies on a suite of real data sets under the JC69 model.

**7. [19 Dubious Ways to Compute the Marginal Likelihood of a Phylogenetic Tree Topology](https://openalex.org/W2903042012)**

> Our newly developed methods are orders of magnitude faster than standard approaches, and in some cases, their accuracy rivals the best established estimators.

**8. [Estimating Bayesian Phylogenetic Information Content](https://openalex.org/W2345412169)**

> The entropy of the posterior distribution compared with the entropy of the prior distribution provides a natural way to measure information content.

**9. [Estimating Bayesian Phylogenetic Information Content](https://openalex.org/W2345412169)**

> Information in data discourages consideration of some hypotheses allowed by the prior, resulting in a posterior distribution that is more concentrated (has lower entropy) than the prior.

**10. [Quantifying MCMC Exploration of Phylogenetic Tree Space](https://openalex.org/W2163838873)**

> In this article, we investigate this problem on phylogenetic tree topologies with a metric that is especially well suited to the task: the subtree prune-and-regraft (SPR) metric.

**11. [Accurate Inference of Tree Topologies from Multiple Sequence Alignments Using Deep Learning](https://openalex.org/W2973043487)**

> Both simulation and empirical studies have identified several "zones" of parameter space where accuracy of some methods can plummet, even for four-taxon trees.

**12. [Accurate Inference of Tree Topologies from Multiple Sequence Alignments Using Deep Learning](https://openalex.org/W2973043487)**

> We show that our approach is highly accurate on simulated data, often outperforming traditional methods, and is remarkably robust to bias-inducing regions of parameter space such as the Felsenstein zone and the Farris zone.

**13. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> Gene flow violates the assumption that ILS is the sole source of gene tree conflict.

**14. [Inconsistency of Species Tree Methods under Gene Flow](https://openalex.org/W2346920492)**

> In other words, species tree methods can be inconsistent under gene flow.

**15. [Phylogenetic Trees and Networks Can Serve as Powerful and Complementary Approaches for Analysis of Genomic Data](https://openalex.org/W2969621323)**

> Explicit phylogenetic network methods have emerged, which can simultaneously account for ILS and gene flow by representing evolutionary history as a directed acyclic graph.

**16. [Phylogenetic Trees and Networks Can Serve as Powerful and Complementary Approaches for Analysis of Genomic Data](https://openalex.org/W2969621323)**

> In this point of view, we highlight some of the strengths and limitations of phylogenetic networks and argue that tree-based inference should not be blindly abandoned in favor of networks simply because they represent more parameter rich models.

**17. [Phytop: a tool for visualizing and recognizing signals of incomplete lineage sorting and hybridization using species trees output from ASTRAL](https://openalex.org/W4404580459)**

> By defining ILS and IH indices to quantify ILS and IH, this tool can detect the extent of ILS and IH among lineages with high reliability, and can visualize them based on the gene tree topology patterns constructed using ASTRAL.

**18. [Phytop: a tool for visualizing and recognizing signals of incomplete lineage sorting and hybridization using species trees output from ASTRAL](https://openalex.org/W4404580459)**

> Phytop is available at https://github.com/zhangrengang/phytop and is expected to contribute to the intuitive and convenient inference of genetic relationships among lineages in future research.

**19. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> The full-likelihood method BPP uses multilocus sequence alignments directly-hence taking into account both gene-tree topologies and branch lengths, by contrast, is capable of detecting ghost introgression in phylogenomic datasets.

**20. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> The method was proposed by Liu and Yu to infer a species tree topology from unrooted topological gene trees.

**21. [Species Tree Inference from Gene Splits by Unrooted STAR Methods](https://openalex.org/W2338844082)**

> Our approach connects to a generalization of the STAR method of Liu, Pearl, and Edwards, and a previous theoretical analysis of it.
