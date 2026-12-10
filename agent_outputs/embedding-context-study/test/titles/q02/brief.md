# How do community detection methods identify modules in a network at different scales?

## Findings

“With novel design principles, CDAPS addresses unmet new challenges, such as identifying hierarchical community structures, comparison of outputs generated from diverse network resources, and easy deployment of new algorithms, to facilitate community-sourced science.” [W3094181912](https://openalex.org/W3094181912)

“Louvain method maximizes modularity by using an agglomerative approach, and is the fastest method for community detection.” [W2940518587](https://openalex.org/W2940518587)

“We define TMNs as proteins that occupy close network positions depending on their coordinates in a topological space.” [W2593024903](https://openalex.org/W2593024903)

“Here, we present High-performance MCL (HipMCL), a parallel implementation of the original MCL algorithm that can run on distributed-memory computers.” [W2781869913](https://openalex.org/W2781869913)

“By exploiting distributed-memory environments, HipMCL clusters large-scale networks several orders of magnitude faster than MCL and enables clustering of even bigger networks.” [W2781869913](https://openalex.org/W2781869913)

## Research directions

Compare HipMCL with MCL, measuring clustering speed and scalability. [W2922454355](https://openalex.org/W2922454355)

Compare topological data analysis (TDA) with other mathematical approaches, measuring identification of topological network modules. [W2593024903](https://openalex.org/W2593024903)

## Open questions

- What are the biological functions associated with the identified communities in breast cancer molecular subtypes?
- How does the modularity of a network change when different community detection algorithms are applied?

## Source excerpts

**1. [Multiscale community detection in Cytoscape](https://openalex.org/W3094181912)**

> With novel design principles, CDAPS addresses unmet new challenges, such as identifying hierarchical community structures, comparison of outputs generated from diverse network resources, and easy deployment of new algorithms, to facilitate community-sourced science.

**2. [A Unified Framework for Community Detection and Network Representation Learning](https://openalex.org/W2810396878)**

> Inspired by the analogy between network representation learning and text modeling, we propose a unified NRL framework by introducing community information of vertices, named as Community-enhanced Network Representation Learning (CNRL).

**3. [A Unified Framework for Community Detection and Network Representation Learning](https://openalex.org/W2810396878)**

> It's intuitive that vertices in the same community tend to connect densely and share common attributes.

**4. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> BACKGROUND: Community detection algorithms are fundamental tools to uncover important features in networks.

**5. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> Louvain method maximizes modularity by using an agglomerative approach, and is the fastest method for community detection.

**6. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> Here we used an advanced mathematical approach named topological data analysis (TDA) to interrogate two perturbed networks.

**7. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> We define TMNs as proteins that occupy close network positions depending on their coordinates in a topological space.

**8. [HipMCL: a high-performance parallel implementation of the Markov clustering algorithm for large-scale networks](https://openalex.org/W2781869913)**

> Here, we present High-performance MCL (HipMCL), a parallel implementation of the original MCL algorithm that can run on distributed-memory computers.

**9. [HipMCL: a high-performance parallel implementation of the Markov clustering algorithm for large-scale networks](https://openalex.org/W2781869913)**

> By exploiting distributed-memory environments, HipMCL clusters large-scale networks several orders of magnitude faster than MCL and enables clustering of even bigger networks.

**10. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> The few existing approaches focus on detecting disjoint communities, even though communities in real graphs are well known to be overlapping.

**11. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> There exist many community detection algorithms, but all of them are not adaptable to the biological context, as these networks are densely connected and the size of biologically relevant modules is quite small.

**12. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> The contribution of this study is 3-fold: first, we present a comprehensive assessment of many classic community detection algorithms for biological networks to identify non-overlapping communities, and propose heuristics to identify small and structurally well-defined communities-core modules.

**13. [Network Modularity in Breast Cancer Molecular Subtypes](https://openalex.org/W2770016723)**

> In this work, we identify modular structures on gene transcriptional networks previously inferred from microarray data of molecular subtypes of breast cancer: luminal A, luminal B, basal, and HER2-enriched.

**14. [Network Modularity in Breast Cancer Molecular Subtypes](https://openalex.org/W2770016723)**

> We analyzed the modules (communities) found in each network to identify particular biological functions (described in the Gene Ontology database) associated to them.

**15. [Clustering drug-drug interaction networks with energy model layouts: community analysis and drug repurposing](https://openalex.org/W2517185844)**

> Using modularity-based and energy-model layout community detection algorithms, we link the network clusters to 9 relevant pharmacological properties.
