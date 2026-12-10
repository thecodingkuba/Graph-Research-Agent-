# How do reconstruction methods infer evolutionary tree topology from aligned sequence observations?

## Findings

“Results: We found that, as expected, maximum likelihood trees from good quality alignments were the most accurate, but also the most computationally intensive.” [W2794335363](https://openalex.org/W2794335363)

“In real data we found that highly conserved core genes, such as those involved in translation, gave an inaccurate tree topology, whereas genes involved in recombination events gave inaccurate branch lengths.” [W2794335363](https://openalex.org/W2794335363)

“Here we present ClonalFrameML, which uses maximum likelihood inference to simultaneously detect recombination in bacterial genomes and account for it in phylogenetic reconstruction.” [W2025021478](https://openalex.org/W2025021478)

“ClonalFrameML can analyse hundreds of genomes in a matter of hours, and we demonstrate its usefulness on simulated and real datasets.” [W2025021478](https://openalex.org/W2025021478)

“In recent years, the study of hybridization and introgression has made significant progress, with ghost introgression-the transfer of genetic material from extinct or unsampled lineages to extant species-emerging as a key area for research.” [W4390875840](https://openalex.org/W4390875840)

## Research directions

Compare ClonalFrameML with maximum likelihood trees, measuring accurate tree topology and branch lengths in real data, especially for highly conserved core genes and genes involved in recombination. [W2794335363](https://openalex.org/W2794335363) [W2025021478](https://openalex.org/W2025021478)

Compare ezTree with single-copy marker genes, measuring reliable phylogenetic relationships for microbial populations. [W2783749239](https://openalex.org/W2783749239)

## Open questions

- What are the systematic biases in the way sequences evolve that lead to errors in phylogenetic trees?
- How does horizontal gene transfer affect the accuracy of phylogenetic reconstruction methods?

## Source excerpts

**1. [Using the Free Program MEGA to Build Phylogenetic Trees from Molecular Data](https://openalex.org/W2512012506)**

> There are several options to choose from when building trees from molecular data in MEGA, but the most commonly used are neighbor joining and maximum likelihood, both of which give good estimates on the relationship between different molecular sequences.

**2. [Efficient Inference of Recent and Ancestral Recombination within Bacterial Populations](https://openalex.org/W2588835098)**

> Inference of an evolutionary tree of bacteria thus relies on accurate identification of the population genetic structure and recombination-derived mosaicism.

**3. [Efficient Inference of Recent and Ancestral Recombination within Bacterial Populations](https://openalex.org/W2588835098)**

> The algorithm detects both recent recombinations (affecting a few isolates) and ancestral recombinations between detected lineages (affecting entire lineages), thus providing insight into recombinations affecting deep branches of the phylogenetic tree.

**4. [Horizontal gene transfer drives the evolution of dependencies in bacteria](https://openalex.org/W4225773836)**

> Our analyses suggest that HGT-enabled gene gains can affect which genes are later lost.

**5. [Horizontal gene transfer drives the evolution of dependencies in bacteria](https://openalex.org/W4225773836)**

> We also find that gaining new routes can promote the loss of ancestral routes ("coupled gains and losses", CGLs).

**6. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> Results: We found that, as expected, maximum likelihood trees from good quality alignments were the most accurate, but also the most computationally intensive.

**7. [Evaluation of phylogenetic reconstruction methods using bacterial whole genomes: a simulation based study](https://openalex.org/W2794335363)**

> In real data we found that highly conserved core genes, such as those involved in translation, gave an inaccurate tree topology, whereas genes involved in recombination events gave inaccurate branch lengths.

**8. [ClonalFrameML: Efficient Inference of Recombination in Whole Bacterial Genomes](https://openalex.org/W2025021478)**

> Here we present ClonalFrameML, which uses maximum likelihood inference to simultaneously detect recombination in bacterial genomes and account for it in phylogenetic reconstruction.

**9. [ClonalFrameML: Efficient Inference of Recombination in Whole Bacterial Genomes](https://openalex.org/W2025021478)**

> ClonalFrameML can analyse hundreds of genomes in a matter of hours, and we demonstrate its usefulness on simulated and real datasets.

**10. [Mapping Phylogenetic Trees to Reveal Distinct Patterns of Evolution](https://openalex.org/W2472378828)**

> We demonstrate detection and resolution of phylogenetic uncertainty in a recent study of anole lizards, leading to alternate hypotheses about their evolutionary relationships.

**11. [Mapping Phylogenetic Trees to Reveal Distinct Patterns of Evolution](https://openalex.org/W2472378828)**

> We use our approach to compare trees derived from different genes of Ebolavirus and find that the VP30 gene has a distinct phylogenetic signature composed of three alternatives that differ in the deep branching structure.

**12. [Systematic errors in phylogenetic trees](https://openalex.org/W3123431131)**

> It thus seems surprising that many aspects of the tree of life are still controversial; conflicting results between large scale phylogenomic studies show that errors remain common despite large datasets.

**13. [Systematic errors in phylogenetic trees](https://openalex.org/W3123431131)**

> These errors often result from systematic biases in the way sequences evolve.

**14. [ezTree: an automated pipeline for identifying phylogenetic marker genes and inferring evolutionary relationships among uncultivated prokaryotic draft genomes](https://openalex.org/W2783749239)**

> Using single-copy marker genes to build genome trees has become increasingly popular for uncultivated species.

**15. [ezTree: an automated pipeline for identifying phylogenetic marker genes and inferring evolutionary relationships among uncultivated prokaryotic draft genomes](https://openalex.org/W2783749239)**

> The automatic identification of marker gene sets among a set of genomes with different assembly qualities has thus become a very important task for inferring reliable phylogenetic relationships for microbial populations.

**16. [Detection of Ghost Introgression Requires Exploiting Topological and Branch Length Information](https://openalex.org/W4390875840)**

> In recent years, the study of hybridization and introgression has made significant progress, with ghost introgression-the transfer of genetic material from extinct or unsampled lineages to extant species-emerging as a key area for research.

**17. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> Phylogenetic analyses are increasingly being performed with data sets that incorporate hundreds of loci.

**18. [The Implications of Incongruence between Gene Tree and Species Tree Topologies for Divergence Time Estimation](https://openalex.org/W4210964506)**

> Due to incomplete lineage sorting, hybridization, and horizontal gene transfer, the gene trees for these loci may often have topologies that differ from each other and from the species tree.

**19. [The Impact of Cross-Species Gene Flow on Species Tree Estimation](https://openalex.org/W3001612159)**

> Several species tree estimation methods are examined, including the majority-vote method based on the most common gene tree topology (with either the true or reconstructed gene trees used), the UPGMA method based on the average sequence distances (or average coalescent times) between species, and the full-likelihood method based on multilocus sequence data.

**20. [Comparative evaluation of maximum parsimony and Bayesian phylogenetic reconstruction using empirical morphological data](https://openalex.org/W2810615648)**

> The number of trees contained in the 95% Bayesian credibility interval was significantly greater than the number of equally parsimonious trees.

**21. [Comparative evaluation of maximum parsimony and Bayesian phylogenetic reconstruction using empirical morphological data](https://openalex.org/W2810615648)**

> We also investigated which factors mostly influenced the topological difference between maximum parsimony and Bayesian tree topologies and found that the number of terminals in morphological matrices was the variable with the highest association with the topological distance between trees inferred by BI and MP.
