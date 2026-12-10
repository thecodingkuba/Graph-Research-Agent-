# How do community detection methods identify modules in a network at different scales?

## Findings

“Louvain method maximizes modularity by using an agglomerative approach, and is the fastest method for community detection.” [W2940518587](https://openalex.org/W2940518587)

“For the Yeast PPI network, the results of Spinglass method are most similar to the results of Louvain method with regard to the size of communities and core pathways they identify, whereas for the Human PPI network, Combo and Spinglass methods yield the most similar results, with Louvain being the next closest.” [W2940518587](https://openalex.org/W2940518587)

“In this work, we identify modular structures on gene transcriptional networks previously inferred from microarray data of molecular subtypes of breast cancer: luminal A, luminal B, basal, and HER2-enriched.” [W2770016723](https://openalex.org/W2770016723)

“We demonstrate that the CDAPS framework can be applied to high-throughput protein-protein interaction networks to gain novel insights, such as the identification of putative new members of known protein complexes.” [W3094181912](https://openalex.org/W3094181912)

“By simulating random networks, we demonstrated that the multiplex-modularity method outperforms the aggregation and consensus approaches when network layers are incomplete or heterogeneous in density.” [W2196880011](https://openalex.org/W2196880011)

## Research directions

Compare MENDER with modern complex models, measuring substantial improvements in tissue structure identification time and accuracy on a million-level brain spatial atlas. [W4390615005](https://openalex.org/W4390615005)

Compare subgraph2vec with recent advancements in Deep Learning and Graph Kernels, measuring learning latent representations of rooted subgraphs from large graphs. [W2781869913](https://openalex.org/W2781869913) [W2468480579](https://openalex.org/W2468480579)

## Open questions

- What are the specific biological functions of the new modules identified by ALPACA in genome-scale networks?

## Source excerpts

**1. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> Louvain method maximizes modularity by using an agglomerative approach, and is the fastest method for community detection.

**2. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> For the Yeast PPI network, the results of Spinglass method are most similar to the results of Louvain method with regard to the size of communities and core pathways they identify, whereas for the Human PPI network, Combo and Spinglass methods yield the most similar results, with Louvain being the next closest.

**3. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> There exist many community detection algorithms, but all of them are not adaptable to the biological context, as these networks are densely connected and the size of biologically relevant modules is quite small.

**4. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> Lastly, we demonstrate, with justification, that "overlapping" community detection algorithms should be the preferred choice for disease module identification since several genes participate in multiple biological functions.

**5. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> Here we used an advanced mathematical approach named topological data analysis (TDA) to interrogate two perturbed networks.

**6. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> We define TMNs as proteins that occupy close network positions depending on their coordinates in a topological space.

**7. [Network Modularity in Breast Cancer Molecular Subtypes](https://openalex.org/W2770016723)**

> Breast cancer is a heterogeneous and complex disease, a clear manifestation of this is its classification into different molecular subtypes.

**8. [Network Modularity in Breast Cancer Molecular Subtypes](https://openalex.org/W2770016723)**

> In this work, we identify modular structures on gene transcriptional networks previously inferred from microarray data of molecular subtypes of breast cancer: luminal A, luminal B, basal, and HER2-enriched.

**9. [Multiscale community detection in Cytoscape](https://openalex.org/W3094181912)**

> We demonstrate that the CDAPS framework can be applied to high-throughput protein-protein interaction networks to gain novel insights, such as the identification of putative new members of known protein complexes.

**10. [MENDER: fast and scalable tissue structure identification in spatial omics data](https://openalex.org/W4390615005)**

> MENDER's scalability makes it freely appliable on a million-level brain spatial atlas.

**11. [MENDER: fast and scalable tissue structure identification in spatial omics data](https://openalex.org/W4390615005)**

> Applied on datasets of 3 brain regions and a whole-brain atlas, MENDER, with biology-driven design, offers substantial improvements over modern complex models while automatically aligning labels across slices, despite using much less running time than the second-fastest.

**12. [Detection of gene communities in multi-networks reveals cancer drivers](https://openalex.org/W2134662941)**

> To extract the relevant biological information from the multi-network we studied its partition into communities.

**13. [Detection of gene communities in multi-networks reveals cancer drivers](https://openalex.org/W2134662941)**

> To this end we applied a consensus clustering algorithm based on state of art community detection methods.

**14. [Clustering drug-drug interaction networks with energy model layouts: community analysis and drug repurposing](https://openalex.org/W2517185844)**

> We present a new approach to analyzing drug-drug interaction networks, based on clustering and topological community detection techniques that are specific to complex network science.

**15. [Clustering drug-drug interaction networks with energy model layouts: community analysis and drug repurposing](https://openalex.org/W2517185844)**

> Using modularity-based and energy-model layout community detection algorithms, we link the network clusters to 9 relevant pharmacological properties.

**16. [Detecting phenotype-driven transitions in regulatory network structure](https://openalex.org/W2805453692)**

> Here, we describe ALPACA (ALtered Partitions Across Community Architectures), a method for comparing two genome-scale networks derived from different phenotypic states to identify condition-specific modules.

**17. [Detecting phenotype-driven transitions in regulatory network structure](https://openalex.org/W2805453692)**

> The functional relevance of these new modules suggests that not only can ALPACA identify structural changes in complex networks, but also that these changes may be relevant for characterizing biological phenotypes.

**18. [Detection of Composite Communities in Multiplex Biological Networks](https://openalex.org/W2424063467)**

> In this work, we propose a mathematical programming model to cluster multiplex biological networks, i.e.

**19. [Detection of Composite Communities in Multiplex Biological Networks](https://openalex.org/W2424063467)**

> A comparative analysis involving partitions of the individual networks, partitions of aggregated networks and partitions generated by similar methods from the literature highlights the ability of SimMod to identify functionally enriched modules.

**20. [Identifying communities from multiplex biological networks](https://openalex.org/W2196880011)**

> The multiplex framework, where biological relationships are represented by different network layers reflecting the various nature of interactions, is expected to retain more information.

**21. [Identifying communities from multiplex biological networks](https://openalex.org/W2196880011)**

> By simulating random networks, we demonstrated that the multiplex-modularity method outperforms the aggregation and consensus approaches when network layers are incomplete or heterogeneous in density.

**22. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> The few existing approaches focus on detecting disjoint communities, even though communities in real graphs are well known to be overlapping.

**23. [HipMCL: a high-performance parallel implementation of the Markov clustering algorithm for large-scale networks](https://openalex.org/W2781869913)**

> Here, we present High-performance MCL (HipMCL), a parallel implementation of the original MCL algorithm that can run on distributed-memory computers.

**24. [HipMCL: a high-performance parallel implementation of the Markov clustering algorithm for large-scale networks](https://openalex.org/W2781869913)**

> By exploiting distributed-memory environments, HipMCL clusters large-scale networks several orders of magnitude faster than MCL and enables clustering of even bigger networks.

**25. [subgraph2vec: Learning Distributed Representations of Rooted Sub-graphs from Large Graphs](https://openalex.org/W2468480579)**

> In this paper, we present subgraph2vec, a novel approach for learning latent representations of rooted subgraphs from large graphs inspired by recent advancements in Deep Learning and Graph Kernels.

**26. [subgraph2vec: Learning Distributed Representations of Rooted Sub-graphs from Large Graphs](https://openalex.org/W2468480579)**

> subgraph2vec leverages on local information obtained from neighbourhoods of nodes to learn their latent representations in an unsupervised fashion.
