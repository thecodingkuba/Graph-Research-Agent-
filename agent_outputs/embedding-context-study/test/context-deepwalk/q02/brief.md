# How do community detection methods identify modules in a network at different scales?

## Findings

“In this work, we identify modular structures on gene transcriptional networks previously inferred from microarray data of molecular subtypes of breast cancer: luminal A, luminal B, basal, and HER2-enriched.” [W2770016723](https://openalex.org/W2770016723)

“We analyzed the modules (communities) found in each network to identify particular biological functions (described in the Gene Ontology database) associated to them.” [W2770016723](https://openalex.org/W2770016723)

“This study integrates multi-omics data of different cancer types with a network-based approach to explore common gene modules among different tumors by running community detection methods on the integrated network.” [W4382462992](https://openalex.org/W4382462992)

“Thus, this study provides a rationale for identifying new gene targets and expanding treatment options across cancer types.” [W4382462992](https://openalex.org/W4382462992)

“To extract the relevant biological information from the multi-network we studied its partition into communities.” [W2134662941](https://openalex.org/W2134662941)

## Research directions

Compare SimMod with individual network partitions, measuring functionally enriched modules identification. [W2424063467](https://openalex.org/W2424063467) [W2196880011](https://openalex.org/W2196880011)

Compare TDA with perturbed networks, measuring topological network modules identification. [W2593024903](https://openalex.org/W2593024903)

## Open questions

- What are the specific biological functions associated with the identified gene modules in breast cancer molecular subtypes?
- How does the integration of multi-omics data with network-based approaches contribute to the identification of prognostic biomarkers across different cancer types?

## Source excerpts

**1. [Network Modularity in Breast Cancer Molecular Subtypes](https://openalex.org/W2770016723)**

> In this work, we identify modular structures on gene transcriptional networks previously inferred from microarray data of molecular subtypes of breast cancer: luminal A, luminal B, basal, and HER2-enriched.

**2. [Network Modularity in Breast Cancer Molecular Subtypes](https://openalex.org/W2770016723)**

> We analyzed the modules (communities) found in each network to identify particular biological functions (described in the Gene Ontology database) associated to them.

**3. [Multi-Omics Data Analysis Identifies Prognostic Biomarkers across Cancers](https://openalex.org/W4382462992)**

> This study integrates multi-omics data of different cancer types with a network-based approach to explore common gene modules among different tumors by running community detection methods on the integrated network.

**4. [Multi-Omics Data Analysis Identifies Prognostic Biomarkers across Cancers](https://openalex.org/W4382462992)**

> Thus, this study provides a rationale for identifying new gene targets and expanding treatment options across cancer types.

**5. [Multiscale community detection in Cytoscape](https://openalex.org/W3094181912)**

> With novel design principles, CDAPS addresses unmet new challenges, such as identifying hierarchical community structures, comparison of outputs generated from diverse network resources, and easy deployment of new algorithms, to facilitate community-sourced science.

**6. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> There exist many community detection algorithms, but all of them are not adaptable to the biological context, as these networks are densely connected and the size of biologically relevant modules is quite small.

**7. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> Lastly, we demonstrate, with justification, that "overlapping" community detection algorithms should be the preferred choice for disease module identification since several genes participate in multiple biological functions.

**8. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> Louvain method maximizes modularity by using an agglomerative approach, and is the fastest method for community detection.

**9. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> For the Yeast PPI network, the results of Spinglass method are most similar to the results of Louvain method with regard to the size of communities and core pathways they identify, whereas for the Human PPI network, Combo and Spinglass methods yield the most similar results, with Louvain being the next closest.

**10. [Detection of gene communities in multi-networks reveals cancer drivers](https://openalex.org/W2134662941)**

> To extract the relevant biological information from the multi-network we studied its partition into communities.

**11. [Detection of gene communities in multi-networks reveals cancer drivers](https://openalex.org/W2134662941)**

> To this end we applied a consensus clustering algorithm based on state of art community detection methods.

**12. [Detection of Composite Communities in Multiplex Biological Networks](https://openalex.org/W2424063467)**

> In this work, we propose a mathematical programming model to cluster multiplex biological networks, i.e.

**13. [Detection of Composite Communities in Multiplex Biological Networks](https://openalex.org/W2424063467)**

> A comparative analysis involving partitions of the individual networks, partitions of aggregated networks and partitions generated by similar methods from the literature highlights the ability of SimMod to identify functionally enriched modules.

**14. [Identifying communities from multiplex biological networks](https://openalex.org/W2196880011)**

> The multiplex framework, where biological relationships are represented by different network layers reflecting the various nature of interactions, is expected to retain more information.

**15. [Identifying communities from multiplex biological networks](https://openalex.org/W2196880011)**

> By simulating random networks, we demonstrated that the multiplex-modularity method outperforms the aggregation and consensus approaches when network layers are incomplete or heterogeneous in density.

**16. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> Here we used an advanced mathematical approach named topological data analysis (TDA) to interrogate two perturbed networks.

**17. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> We define TMNs as proteins that occupy close network positions depending on their coordinates in a topological space.

**18. [Detecting phenotype-driven transitions in regulatory network structure](https://openalex.org/W2805453692)**

> Here, we describe ALPACA (ALtered Partitions Across Community Architectures), a method for comparing two genome-scale networks derived from different phenotypic states to identify condition-specific modules.

**19. [Detecting phenotype-driven transitions in regulatory network structure](https://openalex.org/W2805453692)**

> The functional relevance of these new modules suggests that not only can ALPACA identify structural changes in complex networks, but also that these changes may be relevant for characterizing biological phenotypes.

**20. [A Unified Framework for Community Detection and Network Representation Learning](https://openalex.org/W2810396878)**

> Inspired by the analogy between network representation learning and text modeling, we propose a unified NRL framework by introducing community information of vertices, named as Community-enhanced Network Representation Learning (CNRL).

**21. [A Unified Framework for Community Detection and Network Representation Learning](https://openalex.org/W2810396878)**

> It's intuitive that vertices in the same community tend to connect densely and share common attributes.

**22. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> The few existing approaches focus on detecting disjoint communities, even though communities in real graphs are well known to be overlapping.

**23. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> Despite its simplicity, our model outperforms the existing baselines by a large margin in the task of community recovery.

**24. [Clustering drug-drug interaction networks with energy model layouts: community analysis and drug repurposing](https://openalex.org/W2517185844)**

> We present a new approach to analyzing drug-drug interaction networks, based on clustering and topological community detection techniques that are specific to complex network science.

**25. [Clustering drug-drug interaction networks with energy model layouts: community analysis and drug repurposing](https://openalex.org/W2517185844)**

> Moreover, our clustering approach can be extended for applications such as analyzing drug-target interactions or phenotyping patients in personalized medicine applications.

**26. [subgraph2vec: Learning Distributed Representations of Rooted Sub-graphs from Large Graphs](https://openalex.org/W2468480579)**

> In this paper, we present subgraph2vec, a novel approach for learning latent representations of rooted subgraphs from large graphs inspired by recent advancements in Deep Learning and Graph Kernels.

**27. [subgraph2vec: Learning Distributed Representations of Rooted Sub-graphs from Large Graphs](https://openalex.org/W2468480579)**

> subgraph2vec leverages on local information obtained from neighbourhoods of nodes to learn their latent representations in an unsupervised fashion.
