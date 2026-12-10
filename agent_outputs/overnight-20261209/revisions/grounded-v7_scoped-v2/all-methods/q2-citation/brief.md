# How do community detection methods identify modules in a network at different scales?

## Findings

“We demonstrate that the CDAPS framework can be applied to high-throughput protein-protein interaction networks to gain novel insights, such as the identification of putative new members of known protein complexes.” [W3094181912](https://openalex.org/W3094181912)

“There exist many community detection algorithms, but all of them are not adaptable to the biological context, as these networks are densely connected and the size of biologically relevant modules is quite small.” [W2922454355](https://openalex.org/W2922454355)

“Lastly, we demonstrate, with justification, that "overlapping" community detection algorithms should be the preferred choice for disease module identification since several genes participate in multiple biological functions.” [W2922454355](https://openalex.org/W2922454355)

“Biological networks are known to be highly modular and contain dense "communities" of genes that carry out cellular processes, but these structures change between tissues, during development, and in disease.” [W2805453692](https://openalex.org/W2805453692)

“The functional relevance of these new modules suggests that not only can ALPACA identify structural changes in complex networks, but also that these changes may be relevant for characterizing biological phenotypes.” [W2805453692](https://openalex.org/W2805453692)

## Research directions

Compare SimMod with similar methods from the literature, measuring identification of functionally enriched modules. [W2424063467](https://openalex.org/W2424063467)

Compare Louvain method with agglomerative approach, measuring maximization of modularity. [W2940518587](https://openalex.org/W2940518587)

## Open questions

- What are the specific characteristics of the topological network modules (TNMs) identified in perturbed protein interaction networks?
- How does the Louvain method's agglomerative approach compare to other community detection algorithms in terms of computational efficiency and modularity maximization?

## Source excerpts

**1. [Multiscale community detection in Cytoscape](https://openalex.org/W3094181912)**

> We demonstrate that the CDAPS framework can be applied to high-throughput protein-protein interaction networks to gain novel insights, such as the identification of putative new members of known protein complexes.

**2. [Detection of gene communities in multi-networks reveals cancer drivers](https://openalex.org/W2134662941)**

> To extract the relevant biological information from the multi-network we studied its partition into communities.

**3. [Detection of gene communities in multi-networks reveals cancer drivers](https://openalex.org/W2134662941)**

> To this end we applied a consensus clustering algorithm based on state of art community detection methods.

**4. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> There exist many community detection algorithms, but all of them are not adaptable to the biological context, as these networks are densely connected and the size of biologically relevant modules is quite small.

**5. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> Lastly, we demonstrate, with justification, that "overlapping" community detection algorithms should be the preferred choice for disease module identification since several genes participate in multiple biological functions.

**6. [A Unified Framework for Community Detection and Network Representation Learning](https://openalex.org/W2810396878)**

> Inspired by the analogy between network representation learning and text modeling, we propose a unified NRL framework by introducing community information of vertices, named as Community-enhanced Network Representation Learning (CNRL).

**7. [A Unified Framework for Community Detection and Network Representation Learning](https://openalex.org/W2810396878)**

> It's intuitive that vertices in the same community tend to connect densely and share common attributes.

**8. [Detecting phenotype-driven transitions in regulatory network structure](https://openalex.org/W2805453692)**

> Biological networks are known to be highly modular and contain dense "communities" of genes that carry out cellular processes, but these structures change between tissues, during development, and in disease.

**9. [Detecting phenotype-driven transitions in regulatory network structure](https://openalex.org/W2805453692)**

> The functional relevance of these new modules suggests that not only can ALPACA identify structural changes in complex networks, but also that these changes may be relevant for characterizing biological phenotypes.

**10. [Statistical and Computational Guarantees of Lloyd's Algorithm and its Variants](https://openalex.org/W2560270297)**

> Lloyd's algorithm, proposed in 1957, is still possibly the most widely used clustering algorithm in practice due to its simplicity and empirical performance.

**11. [Statistical and Computational Guarantees of Lloyd's Algorithm and its Variants](https://openalex.org/W2560270297)**

> For the two-mixture case, we only require the initializer to be slightly better than random guess.

**12. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> BACKGROUND: Community detection algorithms are fundamental tools to uncover important features in networks.

**13. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> Louvain method maximizes modularity by using an agglomerative approach, and is the fastest method for community detection.

**14. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> Here we used an advanced mathematical approach named topological data analysis (TDA) to interrogate two perturbed networks.

**15. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> Here we show that disrupted networks contained topological network modules (TNMs) with shared properties that mapped onto distinct locations in networks.

**16. [Detection of Composite Communities in Multiplex Biological Networks](https://openalex.org/W2424063467)**

> In this work, we propose a mathematical programming model to cluster multiplex biological networks, i.e.

**17. [Detection of Composite Communities in Multiplex Biological Networks](https://openalex.org/W2424063467)**

> A comparative analysis involving partitions of the individual networks, partitions of aggregated networks and partitions generated by similar methods from the literature highlights the ability of SimMod to identify functionally enriched modules.
