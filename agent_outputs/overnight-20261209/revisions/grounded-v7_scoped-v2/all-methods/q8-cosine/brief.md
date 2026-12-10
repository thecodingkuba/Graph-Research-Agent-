# How do microscopy pipelines link individual cells over time when objects overlap or divide?

## Findings

“Our reconstruction of dynamic behavior from snapshot measurements is akin to how a kinetoscope allows sequential images to merge into a movie.” [W4390618996](https://openalex.org/W4390618996)

“Here we introduce CytoSPACE, an optimization method for mapping individual cells from a single-cell RNA sequencing atlas to spatial expression profiles.” [W4323320361](https://openalex.org/W4323320361)

“Across diverse platforms and tissue types, we show that CytoSPACE outperforms previous methods with respect to noise tolerance and accuracy, enabling tissue cartography at single-cell resolution.” [W4323320361](https://openalex.org/W4323320361)

“Herein, we propose single-cell spatial position associated co-embeddings (scSpace), an integrative method to identify spatially variable cell subpopulations by reconstructing cells onto a pseudo-space with spatial transcriptome references (Visium, STARmap, Slide-seq, etc.).” [W4367367908](https://openalex.org/W4367367908)

“We benchmark scSpace with both simulated and biological datasets, and demonstrate that scSpace can accurately and robustly identify spatially variated cell subpopulations.” [W4367367908](https://openalex.org/W4367367908)

## Research directions

Compare CytoSPACE with previous methods, measuring noise tolerance and accuracy in mapping individual cells from single-cell RNA sequencing atlases to spatial expression profiles. [W4323320361](https://openalex.org/W4323320361)

Compare scSpace with simulated and biological datasets, measuring accurately and robustly identifying spatially variated cell subpopulations. [W4367367908](https://openalex.org/W4367367908)

## Open questions

- What is the impact of cell-cycle effects on the delineations of cell subpopulations?
- How does the morphometric vector field of cell migrations contribute to the understanding of regulatory programs underlying various organogenesis patterns?

## Source excerpts

**1. [A time- and single-cell-resolved model of murine bone marrow hematopoiesis](https://openalex.org/W4390618996)**

> Our reconstruction of dynamic behavior from snapshot measurements is akin to how a kinetoscope allows sequential images to merge into a movie.

**2. [A time- and single-cell-resolved model of murine bone marrow hematopoiesis](https://openalex.org/W4390618996)**

> We posit that this approach is generally applicable to understanding tissue-scale dynamics at high resolution.

**3. [Three-dimensional intact-tissue sequencing of single-cell transcriptional states](https://openalex.org/W2809368942)**

> We developed and applied a technology for 3D intact-tissue RNA sequencing, termed STARmap (spatially-resolved transcript amplicon readout mapping), which integrates hydrogel-tissue chemistry, targeted signal amplification, and in situ sequencing.

**4. [Three-dimensional intact-tissue sequencing of single-cell transcriptional states](https://openalex.org/W2809368942)**

> Moving to thick tissue blocks, we observed a molecularly defined gradient distribution of excitatory-neuron subtypes across cubic millimeter-scale volumes (>30,000 cells) and a short-range 3D self-clustering in many inhibitory-neuron subtypes that could be identified and described with 3D STARmap.

**5. [Latent periodic process inference from single-cell RNA-seq data](https://openalex.org/W3011486364)**

> To address this, we develop Cyclum, an autoencoder approach identifying circular trajectories in the gene expression space.

**6. [Latent periodic process inference from single-cell RNA-seq data](https://openalex.org/W3011486364)**

> Applying Cyclum to removing cell-cycle effects substantially improves delineations of cell subpopulations, which is useful for establishing various cell atlases and studying tumor heterogeneity.

**7. [High-resolution alignment of single-cell and spatial transcriptomes with CytoSPACE](https://openalex.org/W4323320361)**

> Here we introduce CytoSPACE, an optimization method for mapping individual cells from a single-cell RNA sequencing atlas to spatial expression profiles.

**8. [High-resolution alignment of single-cell and spatial transcriptomes with CytoSPACE](https://openalex.org/W4323320361)**

> Across diverse platforms and tissue types, we show that CytoSPACE outperforms previous methods with respect to noise tolerance and accuracy, enabling tissue cartography at single-cell resolution.

**9. [Joint profiling of chromatin accessibility and gene expression in thousands of single cells](https://openalex.org/W2889236955)**

> Here we describe sci-CAR, a combinatorial indexing-based coassay that jointly profiles chromatin accessibility and mRNA (CAR) in each of thousands of single cells.

**10. [Joint profiling of chromatin accessibility and gene expression in thousands of single cells](https://openalex.org/W2889236955)**

> With the resulting data, we compare the pseudotemporal dynamics of chromatin accessibility and gene expression, reconstruct the chromatin accessibility profiles of cell types defined by RNA profiles, and link cis-regulatory sites to their target genes on the basis of the covariance of chromatin accessibility and transcription across large numbers of single cells.

**11. [Reconstruction of the cell pseudo-space from single-cell RNA sequencing data with scSpace](https://openalex.org/W4367367908)**

> Herein, we propose single-cell spatial position associated co-embeddings (scSpace), an integrative method to identify spatially variable cell subpopulations by reconstructing cells onto a pseudo-space with spatial transcriptome references (Visium, STARmap, Slide-seq, etc.).

**12. [Reconstruction of the cell pseudo-space from single-cell RNA sequencing data with scSpace](https://openalex.org/W4367367908)**

> We benchmark scSpace with both simulated and biological datasets, and demonstrate that scSpace can accurately and robustly identify spatially variated cell subpopulations.

**13. [Spateo: multidimensional spatiotemporal modeling of single-cell spatial transcriptomics](https://openalex.org/W4311107996)**

> Lastly, Spateo introduces the concept of “morphometric vector field” of cell migrations, and integrates spatial differential geometry to unveil regulatory programs underlying various organogenesis patterns of Drosophila.

**14. [Spatial analysis for highly multiplexed imaging data to identify tissue microenvironments](https://openalex.org/W4323347892)**

> We have addressed the challenge of quantifying complex multi-cellular relationships by proposing a statistical method which clusters local indicators of spatial association.

**15. [Generalized and scalable trajectory inference in single-cell omics data with VIA](https://openalex.org/W3200101063)**

> We present VIA, a scalable trajectory inference algorithm that overcomes these limitations by using lazy-teleporting random walks to accurately reconstruct complex cellular trajectories beyond tree-like pathways (e.g., cyclic or disconnected structures).

**16. [Quantification of cell identity from single-cell gene expression profiles](https://openalex.org/W2121711223)**

> Here, we use repositories of cell type-specific transcriptomes to quantify identities from single-cell RNA-seq profiles, accurately classifying cells from Arabidopsis root tips and human glioblastoma tumors.

**17. [Quantification of cell identity from single-cell gene expression profiles](https://openalex.org/W2121711223)**

> Our technique exposes a previously uncharacterized transient collapse of identity distant from the injury site, demonstrating the biological relevance of a quantitative cell identity index.

**18. [Bi-order multimodal integration of single-cell data](https://openalex.org/W4229366049)**

> Here, we present a novel mathematical solution named bi-order canonical correlation analysis (bi-CCA), which extends the widely used CCA approach to iteratively align the rows and the columns between data matrices.

**19. [Bi-order multimodal integration of single-cell data](https://openalex.org/W4229366049)**

> Bi-CCA is generally applicable to combinations of any two single-cell modalities.

**20. [Spatially mapped single-cell chromatin accessibility](https://openalex.org/W3131801204)**

> sciMAP-ATAC produces data of equivalent quality to non-spatial sci-ATAC and retains the positional information of each cell within a 214 micron cubic region, with up to hundreds of tracked positions in a single experiment.
