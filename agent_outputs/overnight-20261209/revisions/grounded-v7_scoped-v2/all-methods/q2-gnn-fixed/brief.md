# How do community detection methods identify modules in a network at different scales?

## Findings

“The contribution of this study is 3-fold: first, we present a comprehensive assessment of many classic community detection algorithms for biological networks to identify non-overlapping communities, and propose heuristics to identify small and structurally well-defined communities-core modules.” [W2922454355](https://openalex.org/W2922454355)

“With novel design principles, CDAPS addresses unmet new challenges, such as identifying hierarchical community structures, comparison of outputs generated from diverse network resources, and easy deployment of new algorithms, to facilitate community-sourced science.” [W3094181912](https://openalex.org/W3094181912)

“It's intuitive that vertices in the same community tend to connect densely and share common attributes.” [W2810396878](https://openalex.org/W2810396878)

“BACKGROUND: Community detection algorithms are fundamental tools to uncover important features in networks.” [W2940518587](https://openalex.org/W2940518587)

“We have established a statistical framework to identify modules and show that approximately one-third of the genes of a plant's genome participate in hundreds of multiplied modules.” [W2289967434](https://openalex.org/W2289967434)

## Research directions

Compare subgraph2vec with existing graph kernels, measuring significant improvements in accuracies on both supervised and unsupervised learning tasks. [W2468480579](https://openalex.org/W2468480579)

Compare Louvain method with other community detection algorithms, measuring maximizes modularity. [W2940518587](https://openalex.org/W2940518587)

## Open questions

- What are the specific characteristics of topological network modules (TNMs) identified in perturbed protein interaction networks?
- How does the adaptive sparse group lasso method improve the identification of cancer-related gene modules compared to traditional methods?

## Source excerpts

**1. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> There exist many community detection algorithms, but all of them are not adaptable to the biological context, as these networks are densely connected and the size of biologically relevant modules is quite small.

**2. [Adapting Community Detection Algorithms for Disease Module Identification in Heterogeneous Biological Networks](https://openalex.org/W2922454355)**

> The contribution of this study is 3-fold: first, we present a comprehensive assessment of many classic community detection algorithms for biological networks to identify non-overlapping communities, and propose heuristics to identify small and structurally well-defined communities-core modules.

**3. [Multiscale community detection in Cytoscape](https://openalex.org/W3094181912)**

> With novel design principles, CDAPS addresses unmet new challenges, such as identifying hierarchical community structures, comparison of outputs generated from diverse network resources, and easy deployment of new algorithms, to facilitate community-sourced science.

**4. [Detecting phenotype-driven transitions in regulatory network structure](https://openalex.org/W2805453692)**

> Biological networks are known to be highly modular and contain dense "communities" of genes that carry out cellular processes, but these structures change between tissues, during development, and in disease.

**5. [Detecting phenotype-driven transitions in regulatory network structure](https://openalex.org/W2805453692)**

> The functional relevance of these new modules suggests that not only can ALPACA identify structural changes in complex networks, but also that these changes may be relevant for characterizing biological phenotypes.

**6. [A Unified Framework for Community Detection and Network Representation Learning](https://openalex.org/W2810396878)**

> Inspired by the analogy between network representation learning and text modeling, we propose a unified NRL framework by introducing community information of vertices, named as Community-enhanced Network Representation Learning (CNRL).

**7. [A Unified Framework for Community Detection and Network Representation Learning](https://openalex.org/W2810396878)**

> It's intuitive that vertices in the same community tend to connect densely and share common attributes.

**8. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> BACKGROUND: Community detection algorithms are fundamental tools to uncover important features in networks.

**9. [Topological and functional comparison of community detection algorithms in biological networks](https://openalex.org/W2940518587)**

> Louvain method maximizes modularity by using an agglomerative approach, and is the fastest method for community detection.

**10. [FamNet: A Framework to Identify Multiplied Modules Driving Pathway Expansion in Plants](https://openalex.org/W2289967434)**

> Identification of such diversified pathways, or modules, is needed to expand our knowledge of biological processes in plants and to understand how biological functions evolve.

**11. [FamNet: A Framework to Identify Multiplied Modules Driving Pathway Expansion in Plants](https://openalex.org/W2289967434)**

> We have established a statistical framework to identify modules and show that approximately one-third of the genes of a plant's genome participate in hundreds of multiplied modules.

**12. [Multi-Omics Data Analysis Identifies Prognostic Biomarkers across Cancers](https://openalex.org/W4382462992)**

> This study integrates multi-omics data of different cancer types with a network-based approach to explore common gene modules among different tumors by running community detection methods on the integrated network.

**13. [Multi-Omics Data Analysis Identifies Prognostic Biomarkers across Cancers](https://openalex.org/W4382462992)**

> Our method does not only identify known cancer-specific biomarker genes, but also proposes new potential biomarkers.

**14. [subgraph2vec: Learning Distributed Representations of Rooted Sub-graphs from Large Graphs](https://openalex.org/W2468480579)**

> subgraph2vec leverages on local information obtained from neighbourhoods of nodes to learn their latent representations in an unsupervised fashion.

**15. [subgraph2vec: Learning Distributed Representations of Rooted Sub-graphs from Large Graphs](https://openalex.org/W2468480579)**

> Our experiments on several benchmark and large-scale real-world datasets reveal that subgraph2vec achieves significant improvements in accuracies over existing graph kernels on both supervised and unsupervised learning tasks.

**16. [Detection of gene communities in multi-networks reveals cancer drivers](https://openalex.org/W2134662941)**

> To extract the relevant biological information from the multi-network we studied its partition into communities.

**17. [Detection of gene communities in multi-networks reveals cancer drivers](https://openalex.org/W2134662941)**

> To this end we applied a consensus clustering algorithm based on state of art community detection methods.

**18. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> Here we used an advanced mathematical approach named topological data analysis (TDA) to interrogate two perturbed networks.

**19. [Identification of Topological Network Modules in Perturbed Protein Interaction Networks](https://openalex.org/W2593024903)**

> Here we show that disrupted networks contained topological network modules (TNMs) with shared properties that mapped onto distinct locations in networks.

**20. [Overlapping Community Detection with Graph Neural Networks](https://openalex.org/W2922080080)**

> The few existing approaches focus on detecting disjoint communities, even though communities in real graphs are well known to be overlapping.

**21. [Multiplex single-cell profiling of chromatin accessibility by combinatorial cellular indexing](https://openalex.org/W1492083415)**

> We identify modules of coordinately regulated chromatin accessibility at the level of single cells both between and within cell types, with a scalable method that may accelerate progress toward a human cell atlas.

**22. [Supervised Community Detection with Line Graph Neural Networks](https://openalex.org/W2898221481)**

> By recasting community detection as a node-wise classification problem on graphs, we can also study it from a learning perspective.

**23. [Supervised Community Detection with Line Graph Neural Networks](https://openalex.org/W2898221481)**

> In particular, we propose to augment GNNs with the non-backtracking operator defined on the line graph of edge adjacencies.

**24. [Grouped Gene Selection of Cancer via Adaptive Sparse Group Lasso Based on Conditional Mutual Information](https://openalex.org/W2762381820)**

> The weighted gene co-expression network on cancer microarray data is employed to identify modules corresponding to biological pathways, based on which a strategy of dividing genes into groups is presented.

**25. [Grouped Gene Selection of Cancer via Adaptive Sparse Group Lasso Based on Conditional Mutual Information](https://openalex.org/W2762381820)**

> Using the conditional mutual information within each divided group, an integrated criterion is proposed and the data-driven weights are constructed.
