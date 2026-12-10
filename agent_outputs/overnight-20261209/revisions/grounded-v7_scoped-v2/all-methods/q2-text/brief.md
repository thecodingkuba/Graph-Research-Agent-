# How do community detection methods identify modules in a network at different scales?

## Findings

“We demonstrate that the CDAPS framework can be applied to high-throughput protein-protein interaction networks to gain novel insights, such as the identification of putative new members of known protein complexes.” [W3094181912](https://openalex.org/W3094181912)

“Louvain method maximizes modularity by using an agglomerative approach, and is the fastest method for community detection.” [W2940518587](https://openalex.org/W2940518587)

“Inspired by the analogy between network representation learning and text modeling, we propose a unified NRL framework by introducing community information of vertices, named as Community-enhanced Network Representation Learning (CNRL).” [W2810396878](https://openalex.org/W2810396878)

“It's intuitive that vertices in the same community tend to connect densely and share common attributes.” [W2810396878](https://openalex.org/W2810396878)

## Research directions

Compare Supervised Community Detection with Line Graph Neural Networks with Node-wise classification problem on graphs, measuring improved community detection performance through learning perspective and GNNs augmentation with non-backtracking operator on line graph of. [W2593024903](https://openalex.org/W2593024903) [W2898221481](https://openalex.org/W2898221481)

Compare Community-enhanced Network Representation Learning (CNRL) with standard network representation learning, measuring enhanced community detection by incorporating community information of vertices. [W2810396878](https://openalex.org/W2810396878)

## Open questions

- What is the impact of community overlap on the identification of disease modules in heterogeneous biological networks?
- How does the choice of community detection algorithm affect the identification of topological network modules in perturbed protein interaction networks?

## Source excerpts

**1. [Multiscale community detection in Cytoscape](https://openalex.org/W3094181912)**

> We demonstrate that the CDAPS framework can be applied to high-throughput protein-protein interaction networks to gain novel insights, such as the identification of putative new members of known protein complexes.

**2. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> There exist many community detection algorithms, but all of them are not adaptable to the biological context, as these networks are densely connected and the size of biologically relevant modules is quite small.

**3. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> Lastly, we demonstrate, with justification, that "overlapping" community detection algorithms should be the preferred choice for disease module identification since several genes participate in multiple biological functions.

**4. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> The few existing approaches focus on detecting disjoint communities, even though communities in real graphs are well known to be overlapping.

**5. [Network Modularity in Breast Cancer Molecular Subtypes](https://openalex.org/W2770016723)**

> In this work, we identify modular structures on gene transcriptional networks previously inferred from microarray data of molecular subtypes of breast cancer: luminal A, luminal B, basal, and HER2-enriched.

**6. [Network Modularity in Breast Cancer Molecular Subtypes](https://openalex.org/W2770016723)**

> We further explored these modules and their associated functions to identify common and unique features that could allow a better level of description of breast cancer, particularly in the basal-like subtype, the most aggressive and poor prognosis manifestation.

**7. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> Here we used an advanced mathematical approach named topological data analysis (TDA) to interrogate two perturbed networks.

**8. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> Here we show that disrupted networks contained topological network modules (TNMs) with shared properties that mapped onto distinct locations in networks.

**9. [Supervised Community Detection with Line Graph Neural Networks](https://openalex.org/W2898221481)**

> By recasting community detection as a node-wise classification problem on graphs, we can also study it from a learning perspective.

**10. [Supervised Community Detection with Line Graph Neural Networks](https://openalex.org/W2898221481)**

> In particular, we propose to augment GNNs with the non-backtracking operator defined on the line graph of edge adjacencies.

**11. [A Unified Framework for Community Detection and Network Representation Learning](https://openalex.org/W2810396878)**

> Inspired by the analogy between network representation learning and text modeling, we propose a unified NRL framework by introducing community information of vertices, named as Community-enhanced Network Representation Learning (CNRL).

**12. [A Unified Framework for Community Detection and Network Representation Learning](https://openalex.org/W2810396878)**

> It's intuitive that vertices in the same community tend to connect densely and share common attributes.

**13. [Detection of gene communities in multi-networks reveals cancer drivers](https://openalex.org/W2134662941)**

> To extract the relevant biological information from the multi-network we studied its partition into communities.

**14. [Detection of gene communities in multi-networks reveals cancer drivers](https://openalex.org/W2134662941)**

> To this end we applied a consensus clustering algorithm based on state of art community detection methods.

**15. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> Louvain method maximizes modularity by using an agglomerative approach, and is the fastest method for community detection.

**16. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> For the Yeast PPI network, the results of Spinglass method are most similar to the results of Louvain method with regard to the size of communities and core pathways they identify, whereas for the Human PPI network, Combo and Spinglass methods yield the most similar results, with Louvain being the next closest.
