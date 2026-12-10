# How do microscopy pipelines link individual cells over time when objects overlap or divide?

## Findings

“SLICE successfully measured the differentiation states of single cells and reconstructed cell differentiation trajectories that have been previously experimentally validated.” [W2561394844](https://openalex.org/W2561394844)

“To uncover these transcriptional trajectories during zebrafish embryogenesis, we sequenced 38,731 cells and developed URD, a simulated diffusion-based computational reconstruction method.” [W2800912249](https://openalex.org/W2800912249)

“URD identified the trajectories of 25 cell types through early somitogenesis, gene expression along them, and their spatial origin in the blastula.” [W2800912249](https://openalex.org/W2800912249)

“From measurements of whole frog embryos spanning zygotic genome activation through early organogenesis, we derived a detailed catalog of cell states in vertebrate development and a map of differentiation across all lineages over time.” [W2800028441](https://openalex.org/W2800028441)

“Here, we set out to integrate several single-cell RNA-sequencing (scRNA-seq) datasets that collectively span mouse gastrulation and organogenesis, supplemented with new profiling of ~150,000 nuclei from approximately embryonic day 8.5 (E8.5) embryos staged in one-somite increments.” [W4220985590](https://openalex.org/W4220985590)

## Research directions

Compare sci-FATE2 with velvetVAE and velvetSDE, measuring improved data quality and modeling accuracy for single-cell trajectories over time, including developmental stages and lineage transitions. [W4396916132](https://openalex.org/W4396916132) [W2561394844](https://openalex.org/W2561394844)

Compare URD with other diffusion-based methods, measuring identification of transcriptional trajectories and cell states during zebrafish embryogenesis, including lineage transitions and spatially-​. [W2800912249](https://openalex.org/W2800912249) [W4220985590](https://openalex.org/W4220985590)

## Open questions

- What are the underlying causes for the observed combinatorial multi-furcation dynamics in early specialized node and blood cells?
- How does the coordination of gene expression kinetics affect the differentiation of erythroid cells in both mouse and human?

## Source excerpts

**1. [Reconstructing developmental trajectories using latent dynamical systems and time-resolved transcriptomics](https://openalex.org/W4396916132)**

> Here, we present a framework that overcomes these limitations: experimentally, we developed sci-FATE2, an optimized method for metabolic labeling with increased data quality, which we used to profile 45,000 embryonic stem (ES) cells differentiating into neural tube identities.

**2. [Reconstructing developmental trajectories using latent dynamical systems and time-resolved transcriptomics](https://openalex.org/W4396916132)**

> Computationally, we developed a two-stage framework for dynamical modeling: VelvetVAE, a variational autoencoder (VAE) for velocity inference that outperforms all other tools tested, and VelvetSDE, a neural stochastic differential equation (nSDE) framework for simulating trajectory distributions.

**3. [A single-embryo, single-cell time-resolved model for mouse gastrulation](https://openalex.org/W3159883015)**

> Rapid transcriptional bifurcations characterize the commitment of early specialized node and blood cells.

**4. [A single-embryo, single-cell time-resolved model for mouse gastrulation](https://openalex.org/W3159883015)**

> However, for most lineages, we observe combinatorial multi-furcation dynamics rather than hierarchical transcriptional transitions.

**5. [Coordinated changes in gene expression kinetics underlie both mouse and human erythroid maturation](https://openalex.org/W3182034091)**

> The most striking discrepancy concerns red blood cell maturation, with velocity-inferred trajectories opposing the true differentiation path.

**6. [Coordinated changes in gene expression kinetics underlie both mouse and human erythroid maturation](https://openalex.org/W3182034091)**

> Investigating the underlying causes reveals a group of genes with a coordinated step-change in transcription, thus violating the assumptions behind current velocity analysis suites, which do not accommodate time-dependent changes in expression dynamics.

**7. [LineageOT is a unified framework for lineage tracing and trajectory inference](https://openalex.org/W3193433935)**

> Here, we present LineageOT, a unified framework for lineage tracing and trajectory inference.

**8. [LineageOT is a unified framework for lineage tracing and trajectory inference](https://openalex.org/W3193433935)**

> We find that lineage data helps disentangle complex state transitions with increased accuracy using fewer measured time points.

**9. [Mpath maps multi-branching single-cell trajectories revealing progenitor cell progression during development](https://openalex.org/W2471791044)**

> Here we present Mpath, an algorithm that derives multi-branching developmental trajectories using neighborhood-based cell state transitions.

**10. [Mpath maps multi-branching single-cell trajectories revealing progenitor cell progression during development](https://openalex.org/W2471791044)**

> The Mpath-generated trajectories detect a branching event at the preDC stage revealing preDC subsets that are exclusively committed to cDC1 or cDC2 lineages.

**11. [Single-Cell RNA-Sequencing Reveals a Continuous Spectrum of Differentiation in Hematopoietic Cells](https://openalex.org/W2269309710)**

> By reconstructing their developmental chronology computationally, we were able to place each cell along a continuum from stem cell to mature cell, refining the traditional lineage tree.

**12. [SLICE: determining cell differentiation and lineage based on single cell entropy](https://openalex.org/W2561394844)**

> We developed SLICE, a novel algorithm that utilizes single-cell RNA-seq (scRNA-seq) to quantitatively measure cellular differentiation states based on single cell entropy and predict cell differentiation lineages via the construction of entropy directed cell trajectories.

**13. [SLICE: determining cell differentiation and lineage based on single cell entropy](https://openalex.org/W2561394844)**

> SLICE successfully measured the differentiation states of single cells and reconstructed cell differentiation trajectories that have been previously experimentally validated.

**14. [Single-cell reconstruction of developmental trajectories during zebrafish embryogenesis](https://openalex.org/W2800912249)**

> To uncover these transcriptional trajectories during zebrafish embryogenesis, we sequenced 38,731 cells and developed URD, a simulated diffusion-based computational reconstruction method.

**15. [Single-cell reconstruction of developmental trajectories during zebrafish embryogenesis](https://openalex.org/W2800912249)**

> URD identified the trajectories of 25 cell types through early somitogenesis, gene expression along them, and their spatial origin in the blastula.

**16. [The dynamics of gene expression in vertebrate embryogenesis at single-cell resolution](https://openalex.org/W2800028441)**

> From measurements of whole frog embryos spanning zygotic genome activation through early organogenesis, we derived a detailed catalog of cell states in vertebrate development and a map of differentiation across all lineages over time.

**17. [Single-cell mapping of gene expression landscapes and lineage in the zebrafish embryo](https://openalex.org/W2802302382)**

> Clonally related cells were often restricted by the state landscape, including a case in which two independent lineages converge on similar fates.

**18. [Single-cell mapping of gene expression landscapes and lineage in the zebrafish embryo](https://openalex.org/W2802302382)**

> Cell fates remained restricted to this landscape in embryos lacking the chordin gene.

**19. [Systematic reconstruction of cellular trajectories across mouse embryogenesis](https://openalex.org/W4220985590)**

> Here, we set out to integrate several single-cell RNA-sequencing (scRNA-seq) datasets that collectively span mouse gastrulation and organogenesis, supplemented with new profiling of ~150,000 nuclei from approximately embryonic day 8.5 (E8.5) embryos staged in one-somite increments.

**20. [Systematic reconstruction of cellular trajectories across mouse embryogenesis](https://openalex.org/W4220985590)**

> Overall, we define cell states at each of 19 successive stages spanning E3.5 to E13.5 and heuristically connect them to their pseudoancestors and pseudodescendants.
