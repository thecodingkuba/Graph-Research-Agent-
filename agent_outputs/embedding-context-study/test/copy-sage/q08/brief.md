# How do microscopy pipelines link individual cells over time when objects overlap or divide?

## Findings

“RESULTS: To overcome this challenge, we enhanced a microfluidic cell-culture device and developed an image analysis pipeline for robust lineage reconstruction.” [W2588998333](https://openalex.org/W2588998333)

“Instead, we show that the variation observed across snapshots with known cell age is captured by cell histories, a single-cell measure obtained from tracking an arbitrary cell of the population back to the ancestor from which it originated.” [W2770907192](https://openalex.org/W2770907192)

“The method we develop, Global Waddington-OT (gWOT), boils down to a smooth convex optimization problem posed globally over all time-points involving entropy-regularized optimal transport.” [W4391333047](https://openalex.org/W4391333047)

## Research directions

Compare Developing an image analysis pipeline for robust lineage reconstruction with Enhanced microfluidic cell-culture device, measuring Robust lineage reconstruction of individual cells over time, overcoming the challenge of overlapping or dividing objects in microscopy data. [W2588998333](https://openalex.org/W2588998333) [W2770907192](https://openalex.org/W2770907192)

Compare Global Waddington-OT (gWOT) for trajectory inference with Limited samples of temporal marginals at each time-point, measuring Recovery of ground truth trajectories from limited samples of temporal marginals, providing an efficient algorithm to recover trajectories. [W4391333047](https://openalex.org/W4391333047)

## Open questions

- What are the specific cell cycle dynamics that can be captured by the proposed image analysis pipeline?
- How does the efficiency of the gWOT algorithm compare to other trajectory inference methods in terms of computational time and accuracy?

## Source excerpts

**1. [Long-term microfluidic tracking of coccoid cyanobacterial cells reveals robust control of division timing](https://openalex.org/W2588998333)**

> RESULTS: To overcome this challenge, we enhanced a microfluidic cell-culture device and developed an image analysis pipeline for robust lineage reconstruction.

**2. [Intercellular Variability in Protein Levels from Stochastic Expression and Noisy Cell Cycle Processes](https://openalex.org/W2517303441)**

> These formulas reveal that random cell-division times not only generate additional extrinsic noise, but also critically affect the mean protein copy numbers and intrinsic noise components.

**3. [Intercellular Variability in Protein Levels from Stochastic Expression and Noisy Cell Cycle Processes](https://openalex.org/W2517303441)**

> Our theoretical results motivate new experimental methods for decomposing protein noise levels from synchronized and asynchronized single-cell expression data.

**4. [A single-embryo, single-cell time-resolved model for mouse gastrulation](https://openalex.org/W3159883015)**

> Using algorithms and precise timing, we infer differentiation flows and lineage specification dynamics over the embryonic transcriptional manifold.

**5. [A single-embryo, single-cell time-resolved model for mouse gastrulation](https://openalex.org/W3159883015)**

> In the mesoderm, dozens of transcription factors combinatorially regulate multifurcations, as we exemplify using time-matched chimeric embryos of Foxc1/Foxc2 mutants.

**6. [Making sense of snapshot data: ergodic principle for clonal cell populations](https://openalex.org/W2770907192)**

> The correspondence between cells of known age in a population with their histories represents an ergodic principle that provides a new interpretation of population snapshot data.

**7. [Making sense of snapshot data: ergodic principle for clonal cell populations](https://openalex.org/W2770907192)**

> Instead, we show that the variation observed across snapshots with known cell age is captured by cell histories, a single-cell measure obtained from tracking an arbitrary cell of the population back to the ancestor from which it originated.

**8. [TrajectoryNet: A Dynamic Optimal Transport Network for Modeling Cellular Dynamics](https://openalex.org/W3006560095)**

> However, these methods cannot model continuous dynamics and non-linear paths that entities can take in these systems.

**9. [Lineage tracing on transcriptional landscapes links state to fate during differentiation](https://openalex.org/W3002219094)**

> Analysis of sister cells also revealed cells to have intrinsic fate biases not detectable by single-cell RNA sequencing.

**10. [Lineage tracing on transcriptional landscapes links state to fate during differentiation](https://openalex.org/W3002219094)**

> Finally, we benchmarked computational methods of dynamic inference from single-cell snapshots, showing that fate choice occurs earlier than is detected by state-of the-art algorithms and that cells progress steadily through pseudotime with precise and consistent dynamics.

**11. [Toward a mathematical theory of trajectory inference](https://openalex.org/W4391333047)**

> The method we develop, Global Waddington-OT (gWOT), boils down to a smooth convex optimization problem posed globally over all time-points involving entropy-regularized optimal transport.

**12. [Toward a mathematical theory of trajectory inference](https://openalex.org/W4391333047)**

> We prove that for a class of stochastic processes it is possible to recover the ground truth trajectories from limited samples of the temporal marginals at each time-point, and provide an efficient algorithm to do so in practice.

**13. [Exact solution of stochastic gene expression models with bursting, cell cycle and replication dynamics](https://openalex.org/W2994626354)**

> The bulk of stochastic gene expression models in the literature do not have an explicit description of the age of a cell within a generation and hence they cannot capture events such as cell division and DNA replication.

**14. [Exact solution of stochastic gene expression models with bursting, cell cycle and replication dynamics](https://openalex.org/W2994626354)**

> Instead, many models incorporate the cell cycle implicitly by assuming that dilution due to cell division can be described by an effective decay reaction with first-order kinetics.

**15. [dropEst: pipeline for accurate estimation of molecular counts in droplet-based single-cell RNA-seq experiments](https://openalex.org/W2809616137)**

> We introduce advanced methods for correcting composition bias and sequencing errors affecting cellular and molecular barcodes to provide more accurate estimates of molecular counts in individual cells.

**16. [dropEst: pipeline for accurate estimation of molecular counts in droplet-based single-cell RNA-seq experiments](https://openalex.org/W2809616137)**

> Here, we describe a flexible pipeline for processing droplet-based transcriptome data that implements barcode corrections, classification of cell quality, and diagnostic information about the droplet libraries.
