# How do community detection methods identify modules in a network at different scales?

## Findings

“With novel design principles, CDAPS addresses unmet new challenges, such as identifying hierarchical community structures, comparison of outputs generated from diverse network resources, and easy deployment of new algorithms, to facilitate community-sourced science.” [W3094181912](https://openalex.org/W3094181912)

“In this work, we identify modular structures on gene transcriptional networks previously inferred from microarray data of molecular subtypes of breast cancer: luminal A, luminal B, basal, and HER2-enriched.” [W2770016723](https://openalex.org/W2770016723)

“We analyzed the modules (communities) found in each network to identify particular biological functions (described in the Gene Ontology database) associated to them.” [W2770016723](https://openalex.org/W2770016723)

“We find that disease associated proteins do not reside within locally dense communities and instead identify connectivity significance as the most predictive quantity.” [W2110553827](https://openalex.org/W2110553827)

“HyMM extracts module partitions from local to global scales by multiscale modularity optimization with exponential sampling, and estimates the disease relatedness of genes in partitions by the abundance of disease-related genes within modules.” [W4213076590](https://openalex.org/W4213076590)

## Research directions

Compare HyMM with local to global scales, measuring disease relatedness of genes in partitions by the abundance of disease-related genes within modules. [W2198225506](https://openalex.org/W2198225506)

Compare Louvain method with agglomerative approach, measuring modularity maximization. [W2940518587](https://openalex.org/W2940518587)

## Open questions

- What are the biological functions associated with the identified modules in breast cancer molecular subtypes?
- How does the identification of disease modules differ from the identification of topological network modules in perturbed protein interaction networks?

## Source excerpts

**1. [Multiscale community detection in Cytoscape](https://openalex.org/W3094181912)**

> With novel design principles, CDAPS addresses unmet new challenges, such as identifying hierarchical community structures, comparison of outputs generated from diverse network resources, and easy deployment of new algorithms, to facilitate community-sourced science.

**2. [Network Modularity in Breast Cancer Molecular Subtypes](https://openalex.org/W2770016723)**

> In this work, we identify modular structures on gene transcriptional networks previously inferred from microarray data of molecular subtypes of breast cancer: luminal A, luminal B, basal, and HER2-enriched.

**3. [Network Modularity in Breast Cancer Molecular Subtypes](https://openalex.org/W2770016723)**

> We analyzed the modules (communities) found in each network to identify particular biological functions (described in the Gene Ontology database) associated to them.

**4. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> There exist many community detection algorithms, but all of them are not adaptable to the biological context, as these networks are densely connected and the size of biologically relevant modules is quite small.

**5. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> Lastly, we demonstrate, with justification, that "overlapping" community detection algorithms should be the preferred choice for disease module identification since several genes participate in multiple biological functions.

**6. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> BACKGROUND: Community detection algorithms are fundamental tools to uncover important features in networks.

**7. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> Louvain method maximizes modularity by using an agglomerative approach, and is the fastest method for community detection.

**8. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> Here we used an advanced mathematical approach named topological data analysis (TDA) to interrogate two perturbed networks.

**9. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> We define TMNs as proteins that occupy close network positions depending on their coordinates in a topological space.

**10. [A DIseAse MOdule Detection (DIAMOnD) Algorithm Derived from a Systematic Analysis of Connectivity Patterns of Disease Proteins in the Human Interactome](https://openalex.org/W2110553827)**

> The identification of these neighborhoods, or disease modules, is therefore a prerequisite of a detailed investigation of a particular pathophenotype.

**11. [A DIseAse MOdule Detection (DIAMOnD) Algorithm Derived from a Systematic Analysis of Connectivity Patterns of Disease Proteins in the Human Interactome](https://openalex.org/W2110553827)**

> We find that disease associated proteins do not reside within locally dense communities and instead identify connectivity significance as the most predictive quantity.

**12. [ModuleDiscoverer: Identification of regulatory modules in protein-protein interaction networks](https://openalex.org/W2949184913)**

> However, their identification is hampered by the detection of protein communities within large-scale, whole-genome PPINs.

**13. [ModuleDiscoverer: Identification of regulatory modules in protein-protein interaction networks](https://openalex.org/W2949184913)**

> This renders the approach computationally challenging for large PPINs implying the need for new strategies.

**14. [HyMM: hybrid method for disease-gene prediction by integrating multiscale module structure](https://openalex.org/W4213076590)**

> HyMM extracts module partitions from local to global scales by multiscale modularity optimization with exponential sampling, and estimates the disease relatedness of genes in partitions by the abundance of disease-related genes within modules.

**15. [HyMM: hybrid method for disease-gene prediction by integrating multiscale module structure](https://openalex.org/W4213076590)**

> Then, a probabilistic model for integration of gene rankings is designed in order to integrate multiple predictions derived from multiscale module partitions and network propagation, and a parameter estimation strategy based on functional information is proposed to further enhance HyMM's predictive power.

**16. [Topological robustness analysis of protein interaction networks reveals key targets for overcoming chemotherapy resistance in glioma](https://openalex.org/W2198225506)**

> Here, we built protein interaction networks associated with chemoresistance to temozolomide, an alkylating agent used in glioma therapy, and analyzed their modular structure and robustness against intentional attack.

**17. [Topological robustness analysis of protein interaction networks reveals key targets for overcoming chemotherapy resistance in glioma](https://openalex.org/W2198225506)**

> Subsequently, network vulnerability was assessed by means of centrality-based attacks based on the removal of node fractions in descending orders of degree, betweenness, or the product of degree and betweenness.
