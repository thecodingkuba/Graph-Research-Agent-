# How do microscopy pipelines link individual cells over time when objects overlap or divide?

## Findings

“RESULTS: To overcome this challenge, we enhanced a microfluidic cell-culture device and developed an image analysis pipeline for robust lineage reconstruction.” [W2588998333](https://openalex.org/W2588998333)

“We show how this is particularly applicable for studying cellular dynamics in data from single-cell RNA sequencing (scRNA-seq) technologies, and that TrajectoryNet improves upon recently proposed static optimal transport-based models that can be used for interpolating cellular distributions.” [W3006560095](https://openalex.org/W3006560095)

“The method we develop, Global Waddington-OT (gWOT), boils down to a smooth convex optimization problem posed globally over all time-points involving entropy-regularized optimal transport.” [W4391333047](https://openalex.org/W4391333047)

“We prove that for a class of stochastic processes it is possible to recover the ground truth trajectories from limited samples of the temporal marginals at each time-point, and provide an efficient algorithm to do so in practice.” [W4391333047](https://openalex.org/W4391333047)

## Research directions

Compare Enhanced microfluidic cell-culture device and image analysis pipeline with No specific comparator mentioned, measuring Robust lineage reconstruction of individual cells over time. [W2588998333](https://openalex.org/W2588998333) [W3006560095](https://openalex.org/W3006560095) [W4391333047](https://openalex.org/W4391333047)

Compare Global Waddington-OT (gWOT) and efficient algorithm with No specific comparator mentioned, measuring Recovery of ground truth trajectories from limited samples of temporal marginals. [W4391333047](https://openalex.org/W4391333047)

## Open questions

- What is the effect of cell cycle duration on the accuracy of the global Waddington-OT method?
- How does the continuous Dice coefficient improve the evaluation of probabilistic segmentations in single-cell RNA sequencing?

## Source excerpts

**1. [Long-term microfluidic tracking of coccoid cyanobacterial cells reveals robust control of division timing](https://openalex.org/W2588998333)**

> RESULTS: To overcome this challenge, we enhanced a microfluidic cell-culture device and developed an image analysis pipeline for robust lineage reconstruction.

**2. [Shaping bacterial population behavior through computer-interfaced control of individual cells](https://openalex.org/W2767587403)**

> Investigating such behavior in detail requires measuring and controlling populations at the single-cell level alongside precisely specified interactions and environmental characteristics.

**3. [Integrated time-lapse and single-cell transcription studies highlight the variable and dynamic nature of human hematopoietic cell fate commitment](https://openalex.org/W2950647373)**

> We address this issue by characterising transcriptional changes in cord blood-derived CD34+ cells at the single-cell level and integrating data with cell division history and morphological changes determined by time-lapse microscopy.

**4. [Integrated time-lapse and single-cell transcription studies highlight the variable and dynamic nature of human hematopoietic cell fate commitment](https://openalex.org/W2950647373)**

> We show that major transcriptional changes leading to a multilineage-primed gene expression state occur very rapidly during the first cell cycle.

**5. [TrajectoryNet: A Dynamic Optimal Transport Network for Modeling Cellular Dynamics](https://openalex.org/W3006560095)**

> We show how this is particularly applicable for studying cellular dynamics in data from single-cell RNA sequencing (scRNA-seq) technologies, and that TrajectoryNet improves upon recently proposed static optimal transport-based models that can be used for interpolating cellular distributions.

**6. [Toward a mathematical theory of trajectory inference](https://openalex.org/W4391333047)**

> The method we develop, Global Waddington-OT (gWOT), boils down to a smooth convex optimization problem posed globally over all time-points involving entropy-regularized optimal transport.

**7. [Toward a mathematical theory of trajectory inference](https://openalex.org/W4391333047)**

> We prove that for a class of stochastic processes it is possible to recover the ground truth trajectories from limited samples of the temporal marginals at each time-point, and provide an efficient algorithm to do so in practice.

**8. [Continuous Dice Coefficient: a Method for Evaluating Probabilistic Segmentations](https://openalex.org/W2798305197)**

> Methods We extend the definition of the classical Dice coefficient (DC) overlap to facilitate the direct comparison of a ground truth binary image with a probabilistic map.

**9. [Continuous Dice Coefficient: a Method for Evaluating Probabilistic Segmentations](https://openalex.org/W2798305197)**

> Conclusion The cDC is well defined for probabilistic segmentation, less biased to structure’s size and more robust to partial volume effects in comparison to DC.

**10. [Intercellular Variability in Protein Levels from Stochastic Expression and Noisy Cell Cycle Processes](https://openalex.org/W2517303441)**

> Moreover, as many mRNA/protein species are expressed at low-copy numbers, errors incurred in partitioning of molecules between two daughter cells are significant.

**11. [Intercellular Variability in Protein Levels from Stochastic Expression and Noisy Cell Cycle Processes](https://openalex.org/W2517303441)**

> We derive analytical formulas for the total noise in protein levels when the cell-cycle duration follows a general class of probability distributions.

**12. [A single-cell atlas of mouse lung development](https://openalex.org/W4200015744)**

> Combining computational fate-likelihood prediction with RNA in situ hybridization and immunofluorescence, we explore lineage relationships during the saccular to alveolar stage transition.

**13. [A single-cell atlas of mouse lung development](https://openalex.org/W4200015744)**

> We provide an integrated view of cellular dynamics in epithelial, endothelial and mesenchymal cell populations during lung organogenesis.

**14. [GeneSwitches: ordering gene expression and functional events in single-cell experiments](https://openalex.org/W3006526394)**

> We present GeneSwitches, a tool that takes any single-cell pseudo-time trajectory and determines the precise order of gene expression and functional-event changes over time.
