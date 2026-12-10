# How do microscopy pipelines link individual cells over time when objects overlap or divide?

## Findings

“These studies highlight how Slide-seq provides a scalable method for obtaining spatially resolved gene expression data at resolutions comparable to the sizes of individual cells.” [W2915848182](https://openalex.org/W2915848182)

“To elucidate spatial gene expression variation, we present SpaGCN, a graph convolutional network approach that integrates gene expression, spatial location and histology in spatial transcriptomics data analysis.” [W3108118546](https://openalex.org/W3108118546)

“Through graph convolution, SpaGCN aggregates gene expression of each spot from its neighboring spots, which enables the identification of spatial domains with coherent expression and histology.” [W3108118546](https://openalex.org/W3108118546)

“To better characterize the spatial similarity at the boundary of spatial domains, STAGATE adopts an attention mechanism to adaptively learn the similarity of neighboring spots, and an optional cell type-aware module through integrating the pre-clustering of gene expressions.” [W4226192560](https://openalex.org/W4226192560)

“STAGATE could substantially improve the identification accuracy of spatial domains, and denoise the data while preserving spatial expression patterns.” [W4226192560](https://openalex.org/W4226192560)

## Research directions

Compare Slide-seq with other methods, measuring spatially resolved gene expression data at resolutions comparable to the sizes of individual cells. [W2915848182](https://openalex.org/W2915848182)

Compare SpaGCN with other methods, measuring spatial gene expression variation. [W3108118546](https://openalex.org/W3108118546)

## Open questions

- What is the most effective way to integrate gene expression, spatial location, and histology data to identify spatial domains and spatially variable genes?
- How does the attention mechanism in STAGATE improve the identification accuracy of spatial domains and denoise the data while preserving spatial expression patterns?

## Source excerpts

**1. [Slide-seq: A scalable technology for measuring genome-wide expression at high spatial resolution](https://openalex.org/W2915848182)**

> These studies highlight how Slide-seq provides a scalable method for obtaining spatially resolved gene expression data at resolutions comparable to the sizes of individual cells.

**2. [SpaGCN: Integrating gene expression, spatial location and histology to identify spatial domains and spatially variable genes by graph convolutional network](https://openalex.org/W3108118546)**

> To elucidate spatial gene expression variation, we present SpaGCN, a graph convolutional network approach that integrates gene expression, spatial location and histology in spatial transcriptomics data analysis.

**3. [SpaGCN: Integrating gene expression, spatial location and histology to identify spatial domains and spatially variable genes by graph convolutional network](https://openalex.org/W3108118546)**

> Through graph convolution, SpaGCN aggregates gene expression of each spot from its neighboring spots, which enables the identification of spatial domains with coherent expression and histology.

**4. [Deciphering spatial domains from spatially resolved transcriptomics with an adaptive graph attention auto-encoder](https://openalex.org/W4226192560)**

> To better characterize the spatial similarity at the boundary of spatial domains, STAGATE adopts an attention mechanism to adaptively learn the similarity of neighboring spots, and an optional cell type-aware module through integrating the pre-clustering of gene expressions.

**5. [Deciphering spatial domains from spatially resolved transcriptomics with an adaptive graph attention auto-encoder](https://openalex.org/W4226192560)**

> STAGATE could substantially improve the identification accuracy of spatial domains, and denoise the data while preserving spatial expression patterns.

**6. [Benchmarking atlas-level data integration in single-cell genomics](https://openalex.org/W4225598893)**

> To guide integration method choice, we benchmarked 68 method and preprocessing combinations on 85 batches of gene expression, chromatin accessibility and simulation data from 23 publications, altogether representing >1.2 million cells distributed in 13 atlas-level integration tasks.

**7. [High resolution mapping of the tumor microenvironment using integrated single-cell, spatial and in situ analysis](https://openalex.org/W4389938094)**

> Here, we demonstrate that each technology alone provides information about molecular signatures relevant to understanding cancer heterogeneity; however, it is the integration of these technologies that leads to deeper insights, ushering in discoveries that will progress oncology research and the development of diagnostics and therapeutics.
