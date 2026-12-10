# How do microscopy pipelines link individual cells over time when objects overlap or divide?

## Findings

“RESULTS: To overcome this challenge, we enhanced a microfluidic cell-culture device and developed an image analysis pipeline for robust lineage reconstruction.” [W2588998333](https://openalex.org/W2588998333)

“Conclusion The cDC is well defined for probabilistic segmentation, less biased to structure’s size and more robust to partial volume effects in comparison to DC.” [W2798305197](https://openalex.org/W2798305197)

“We present TrajectoryNet, which controls the continuous paths taken between distributions to produce dynamic optimal transport.” [W3006560095](https://openalex.org/W3006560095)

“Instead, we show that the variation observed across snapshots with known cell age is captured by cell histories, a single-cell measure obtained from tracking an arbitrary cell of the population back to the ancestor from which it originated.” [W2770907192](https://openalex.org/W2770907192)

“Our analysis highlights the dynamic nature and variable timing of cell fate commitment in hematopoietic cells, links the gene expression pattern to cell morphology, and identifies a new category of cells with fluctuating phenotypic characteristics, demonstrating the complexity of the fate decision process (which is different from a simple binary switch between 2 options, as it is usually envisioned).” [W2950647373](https://openalex.org/W2950647373)

## Research directions

Compare Developing an image analysis pipeline for robust lineage reconstruction with No specific comparator mentioned, measuring Robust lineage reconstruction of individual cells over time, overcoming challenges of overlapping or dividing objects in microscopy data. [W2588998333](https://openalex.org/W2588998333) [W2770907192](https://openalex.org/W2770907192)

Compare TrajectoryNet: A Dynamic Optimal Transport Network for Modeling Cellular Dynamics with No specific comparator mentioned, measuring Dynamic optimal transport of continuous paths between distributions, controlling the continuous paths taken between distributions. [W3006560095](https://openalex.org/W3006560095)

## Open questions

- What is the effect of cell division timing on the mean protein copy numbers and intrinsic noise components?
- How does the ergodic principle apply to the variation observed across snapshots with known cell age in clonal cell populations?

## Source excerpts

**1. [Long-term microfluidic tracking of coccoid cyanobacterial cells reveals robust control of division timing](https://openalex.org/W2588998333)**

> RESULTS: To overcome this challenge, we enhanced a microfluidic cell-culture device and developed an image analysis pipeline for robust lineage reconstruction.

**2. [Shaping bacterial population behavior through computer-interfaced control of individual cells](https://openalex.org/W2767587403)**

> Here we present an automated, programmable platform that combines image-based gene expression and growth measurements with on-line optogenetic expression control for hundreds of individual Escherichia coli cells over days, in a dynamically adjustable environment.

**3. [Shaping bacterial population behavior through computer-interfaced control of individual cells](https://openalex.org/W2767587403)**

> These examples showcase the potential for real-time integration of theoretical models with measurement and control of many individual cells to investigate and engineer microbial population behavior.

**4. [Toward a mathematical theory of trajectory inference](https://openalex.org/W4391333047)**

> We prove that for a class of stochastic processes it is possible to recover the ground truth trajectories from limited samples of the temporal marginals at each time-point, and provide an efficient algorithm to do so in practice.

**5. [Continuous Dice Coefficient: a Method for Evaluating Probabilistic Segmentations](https://openalex.org/W2798305197)**

> Methods We extend the definition of the classical Dice coefficient (DC) overlap to facilitate the direct comparison of a ground truth binary image with a probabilistic map.

**6. [Continuous Dice Coefficient: a Method for Evaluating Probabilistic Segmentations](https://openalex.org/W2798305197)**

> Conclusion The cDC is well defined for probabilistic segmentation, less biased to structure’s size and more robust to partial volume effects in comparison to DC.

**7. [TrajectoryNet: A Dynamic Optimal Transport Network for Modeling Cellular Dynamics](https://openalex.org/W3006560095)**

> We present TrajectoryNet, which controls the continuous paths taken between distributions to produce dynamic optimal transport.

**8. [Intercellular Variability in Protein Levels from Stochastic Expression and Noisy Cell Cycle Processes](https://openalex.org/W2517303441)**

> We derive analytical formulas for the total noise in protein levels when the cell-cycle duration follows a general class of probability distributions.

**9. [Intercellular Variability in Protein Levels from Stochastic Expression and Noisy Cell Cycle Processes](https://openalex.org/W2517303441)**

> These formulas reveal that random cell-division times not only generate additional extrinsic noise, but also critically affect the mean protein copy numbers and intrinsic noise components.

**10. [Making sense of snapshot data: ergodic principle for clonal cell populations](https://openalex.org/W2770907192)**

> The correspondence between cells of known age in a population with their histories represents an ergodic principle that provides a new interpretation of population snapshot data.

**11. [Making sense of snapshot data: ergodic principle for clonal cell populations](https://openalex.org/W2770907192)**

> Instead, we show that the variation observed across snapshots with known cell age is captured by cell histories, a single-cell measure obtained from tracking an arbitrary cell of the population back to the ancestor from which it originated.

**12. [Integrated time-lapse and single-cell transcription studies highlight the variable and dynamic nature of human hematopoietic cell fate commitment](https://openalex.org/W2950647373)**

> We address this issue by characterising transcriptional changes in cord blood-derived CD34+ cells at the single-cell level and integrating data with cell division history and morphological changes determined by time-lapse microscopy.

**13. [Integrated time-lapse and single-cell transcription studies highlight the variable and dynamic nature of human hematopoietic cell fate commitment](https://openalex.org/W2950647373)**

> Our analysis highlights the dynamic nature and variable timing of cell fate commitment in hematopoietic cells, links the gene expression pattern to cell morphology, and identifies a new category of cells with fluctuating phenotypic characteristics, demonstrating the complexity of the fate decision process (which is different from a simple binary switch between 2 options, as it is usually envisioned).

**14. [Cell size distribution of lineage data: Analytic results and parameter inference](https://openalex.org/W3133020697)**

> Here, we formulate a piecewise deterministic Markov model describing the evolution of the cell size over many generations, for all three cell size homeostasis strategies (timer, sizer, and adder).

**15. [Cell size distribution of lineage data: Analytic results and parameter inference](https://openalex.org/W3133020697)**

> The model is solved to obtain an analytical expression for the non-Gaussian cell size distribution in a cell lineage; the theory is used to understand how the shape of the distribution is influenced by the parameters controlling the dynamics of the cell cycle and by the choice of cell tracking protocol.

**16. [Lineage tracing on transcriptional landscapes links state to fate during differentiation](https://openalex.org/W3002219094)**

> Here, we used expressed DNA barcodes to clonally trace transcriptomes over time and applied this to study fate determination in hematopoiesis.

**17. [Lineage tracing on transcriptional landscapes links state to fate during differentiation](https://openalex.org/W3002219094)**

> Finally, we benchmarked computational methods of dynamic inference from single-cell snapshots, showing that fate choice occurs earlier than is detected by state-of the-art algorithms and that cells progress steadily through pseudotime with precise and consistent dynamics.
