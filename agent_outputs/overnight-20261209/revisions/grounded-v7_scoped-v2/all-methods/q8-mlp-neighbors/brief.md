# How do microscopy pipelines link individual cells over time when objects overlap or divide?

## Findings

“Our reconstruction of dynamic behavior from snapshot measurements is akin to how a kinetoscope allows sequential images to merge into a movie.” [W4390618996](https://openalex.org/W4390618996)

“URD identified the trajectories of 25 cell types through early somitogenesis, gene expression along them, and their spatial origin in the blastula.” [W2800912249](https://openalex.org/W2800912249)

“Recently, single-cell atlases comprehensively charted embryonic transcriptional landscapes, yet inference of the coordinated dynamics of cells over such atlases remains challenging.” [W3159883015](https://openalex.org/W3159883015)

“Here we present Mpath, an algorithm that derives multi-branching developmental trajectories using neighborhood-based cell state transitions.” [W2471791044](https://openalex.org/W2471791044)

“From measurements of whole frog embryos spanning zygotic genome activation through early organogenesis, we derived a detailed catalog of cell states in vertebrate development and a map of differentiation across all lineages over time.” [W2800028441](https://openalex.org/W2800028441)

## Research directions

Compare Mpath with other algorithms, measuring more accurate multi-branching developmental trajectories identification. [W3011486364](https://openalex.org/W3011486364)

Compare CellRouter with other single-cell analysis platforms, measuring reconstruction of complex cell-state transition trajectories. [W2793006183](https://openalex.org/W2793006183)

## Open questions

- What are the specific cell types involved in the branching event detected by Mpath?
- How does the use of consensus non-negative matrix factorization (cNMF) in identifying gene expression programs compare to other methods?

## Source excerpts

**1. [A time- and single-cell-resolved model of murine bone marrow hematopoiesis](https://openalex.org/W4390618996)**

> Our reconstruction of dynamic behavior from snapshot measurements is akin to how a kinetoscope allows sequential images to merge into a movie.

**2. [A time- and single-cell-resolved model of murine bone marrow hematopoiesis](https://openalex.org/W4390618996)**

> We posit that this approach is generally applicable to understanding tissue-scale dynamics at high resolution.

**3. [Aligning Single-Cell Developmental and Reprogramming Trajectories Identifies Molecular Determinants of Myogenic Reprogramming Outcome](https://openalex.org/W2951520489)**

> Single-cell trajectory alignment enables rigorous quantitative comparisons between biological trajectories found in diverse processes in development, reprogramming, and other contexts.

**4. [Single-cell reconstruction of developmental trajectories during zebrafish embryogenesis](https://openalex.org/W2800912249)**

> URD identified the trajectories of 25 cell types through early somitogenesis, gene expression along them, and their spatial origin in the blastula.

**5. [Single-cell reconstruction of developmental trajectories during zebrafish embryogenesis](https://openalex.org/W2800912249)**

> Some wild-type developmental branch points contained cells that express genes characteristic of multiple fates.

**6. [A single-embryo, single-cell time-resolved model for mouse gastrulation](https://openalex.org/W3159883015)**

> Recently, single-cell atlases comprehensively charted embryonic transcriptional landscapes, yet inference of the coordinated dynamics of cells over such atlases remains challenging.

**7. [A single-embryo, single-cell time-resolved model for mouse gastrulation](https://openalex.org/W3159883015)**

> Rapid transcriptional bifurcations characterize the commitment of early specialized node and blood cells.

**8. [Mpath maps multi-branching single-cell trajectories revealing progenitor cell progression during development](https://openalex.org/W2471791044)**

> Here we present Mpath, an algorithm that derives multi-branching developmental trajectories using neighborhood-based cell state transitions.

**9. [Mpath maps multi-branching single-cell trajectories revealing progenitor cell progression during development](https://openalex.org/W2471791044)**

> The Mpath-generated trajectories detect a branching event at the preDC stage revealing preDC subsets that are exclusively committed to cDC1 or cDC2 lineages.

**10. [Unsupervised Trajectory Analysis of Single-Cell RNA-Seq and Imaging Data Reveals Alternative Tuft Cell Origins in the Gut](https://openalex.org/W2770880161)**

> Here, we introduce p-Creode, an unsupervised algorithm that produces multi-branching graphs from single-cell data, compares graphs with differing topologies, and infers a statistically robust hierarchy of cell-state transitions that define developmental trajectories.

**11. [Continuum of Gene-Expression Profiles Provides Spatial Division of Labor within a Differentiated Cell Type](https://openalex.org/W2908901018)**

> To address this, we develop a theory to understand how a continuum provides division of labor in a tissue in which cells collectively contribute to several tasks.

**12. [Continuum of Gene-Expression Profiles Provides Spatial Division of Labor within a Differentiated Cell Type](https://openalex.org/W2908901018)**

> This approach can be generally applied to other tissues.

**13. [The dynamics of gene expression in vertebrate embryogenesis at single-cell resolution](https://openalex.org/W2800028441)**

> From measurements of whole frog embryos spanning zygotic genome activation through early organogenesis, we derived a detailed catalog of cell states in vertebrate development and a map of differentiation across all lineages over time.

**14. [Systematic reconstruction of cellular trajectories across mouse embryogenesis](https://openalex.org/W4220985590)**

> Here, we set out to integrate several single-cell RNA-sequencing (scRNA-seq) datasets that collectively span mouse gastrulation and organogenesis, supplemented with new profiling of ~150,000 nuclei from approximately embryonic day 8.5 (E8.5) embryos staged in one-somite increments.

**15. [Systematic reconstruction of cellular trajectories across mouse embryogenesis](https://openalex.org/W4220985590)**

> Overall, we define cell states at each of 19 successive stages spanning E3.5 to E13.5 and heuristically connect them to their pseudoancestors and pseudodescendants.

**16. [Reconstructing developmental trajectories using latent dynamical systems and time-resolved transcriptomics](https://openalex.org/W4396916132)**

> Here, we present a framework that overcomes these limitations: experimentally, we developed sci-FATE2, an optimized method for metabolic labeling with increased data quality, which we used to profile 45,000 embryonic stem (ES) cells differentiating into neural tube identities.

**17. [Reconstructing developmental trajectories using latent dynamical systems and time-resolved transcriptomics](https://openalex.org/W4396916132)**

> These recapitulate underlying dataset distributions and capture features such as decision boundaries between alternative fates and fate-specific gene expression.

**18. [CoSpar identifies early cell fate biases from single-cell transcriptomic and lineage information](https://openalex.org/W4213289544)**

> In datasets representing hematopoiesis, reprogramming, and directed differentiation, CoSpar identifies fate biases not previously detected, predicting transcription factors and receptors implicated in fate choice.

**19. [CoSpar identifies early cell fate biases from single-cell transcriptomic and lineage information](https://openalex.org/W4213289544)**

> CoSpar is robust to severe down-sampling and dispersion of lineage data, which enables simpler, lower-cost experimental designs and requires less calibration.

**20. [Single-cell proteo-genomic reference maps of the hematopoietic system enable the purification and massive profiling of precisely defined cell states](https://openalex.org/W3215605010)**

> These reference maps enable the automatic design of cost-effective high-throughput cytometry schemes that outperform state-of-the-art approaches, accurately reflect complex topologies of cellular systems and permit the purification of precisely defined cell states.

**21. [Single-cell proteo-genomic reference maps of the hematopoietic system enable the purification and massive profiling of precisely defined cell states](https://openalex.org/W3215605010)**

> Here, we have generated high-content single-cell proteo-genomic reference maps of human blood and bone marrow that quantitatively link the expression of up to 197 surface markers to cellular identities and biological processes across all main hematopoietic cell types in healthy aging and leukemia.

**22. [Slingshot: cell lineage and pseudotime inference for single-cell transcriptomics](https://openalex.org/W2951799803)**

> RESULTS: We introduce Slingshot, a novel method for inferring cell lineages and pseudotimes from single-cell gene expression data.

**23. [Slingshot: cell lineage and pseudotime inference for single-cell transcriptomics](https://openalex.org/W2951799803)**

> Accurate lineage inference is a critical step in the identification of dynamic temporal gene expression.

**24. [Latent periodic process inference from single-cell RNA-seq data](https://openalex.org/W3011486364)**

> To address this, we develop Cyclum, an autoencoder approach identifying circular trajectories in the gene expression space.

**25. [Latent periodic process inference from single-cell RNA-seq data](https://openalex.org/W3011486364)**

> Applying Cyclum to removing cell-cycle effects substantially improves delineations of cell subpopulations, which is useful for establishing various cell atlases and studying tumor heterogeneity.

**26. [Reconstructing cell cycle pseudo time-series via single-cell transcriptome data](https://openalex.org/W2625783081)**

> Here we develop a traveling salesman problem and hidden Markov model-based computational method named reCAT, to recover cell cycle along time for unsynchronized single-cell transcriptome data.

**27. [Reconstructing cell cycle pseudo time-series via single-cell transcriptome data](https://openalex.org/W2625783081)**

> Thus, reCAT shows the potential to elucidate diverse profiles of cell cycle, as well as other cyclic or circadian processes (e.g., in liver), on single-cell resolution.

**28. [Identifying gene expression programs of cell-type identity and cellular activity with single-cell RNA-Seq](https://openalex.org/W2958554910)**

> Here, we benchmark and enhance the use of matrix factorization to solve this problem.

**29. [Identifying gene expression programs of cell-type identity and cellular activity with single-cell RNA-Seq](https://openalex.org/W2958554910)**

> We show with simulations that a method we call consensus non-negative matrix factorization (cNMF) accurately infers identity and activity programs, including their relative contributions in each cell.

**30. [Reconstruction of complex single-cell trajectories using CellRouter](https://openalex.org/W2793006183)**

> Here, we present CellRouter, a multifaceted single-cell analysis platform that identifies complex cell-state transition trajectories by using flow networks to explore the subpopulation structure of multi-dimensional, single-cell omics data.

**31. [Reconstruction of complex single-cell trajectories using CellRouter](https://openalex.org/W2793006183)**

> We demonstrate its versatility by applying CellRouter to single-cell RNA sequencing data sets to reconstruct cell-state transition trajectories during hematopoietic stem and progenitor cell (HSPC) differentiation to the erythroid, myeloid and lymphoid lineages, as well as during re-specification of cell identity by cellular reprogramming of monocytes and B-cells to HSPCs.
