# Which tracking methods maintain cell identities through segmentation errors and cell division?

## Findings

“Balanced average Hausdorff distance is more suitable for rankings and quality assessment of segmentations than average Hausdorff distance.” [W3125779006](https://openalex.org/W3125779006)

“These formulas reveal that random cell-division times not only generate additional extrinsic noise, but also critically affect the mean protein copy numbers and intrinsic noise components.” [W2517303441](https://openalex.org/W2517303441)

## Research directions

Compare Balanced average Hausdorff distance with Average Hausdorff distance, measuring reduced ranking errors and improved suitability for segmentation performance assessment. [W3125779006](https://openalex.org/W3125779006)

Compare Two-layer size control strategies (sizer-timer or adder-timer) with No intervention, measuring maintained constant mean concentrations and minimised concentration noise. [W4301181120](https://openalex.org/W4301181120)

## Open questions

- What are the optimal conditions to suppress cell division-induced concentration oscillations?
- How does mRNA concentration and number distributions differ in growing and dividing cells?

## Source excerpts

**1. [On the usage of average Hausdorff distance for segmentation performance assessment: hidden error when used for ranking](https://openalex.org/W3125779006)**

> Balanced average Hausdorff distance is more suitable for rankings and quality assessment of segmentations than average Hausdorff distance.

**2. [On the usage of average Hausdorff distance for segmentation performance assessment: hidden error when used for ranking](https://openalex.org/W3125779006)**

> We identified, however, ranking errors of average Hausdorff distance making it less suitable for applications in segmentation performance assessment.

**3. [Exact solution of stochastic gene expression models with bursting, cell cycle and replication dynamics](https://openalex.org/W2994626354)**

> Instead, many models incorporate the cell cycle implicitly by assuming that dilution due to cell division can be described by an effective decay reaction with first-order kinetics.

**4. [Exact solution of stochastic gene expression models with bursting, cell cycle and replication dynamics](https://openalex.org/W2994626354)**

> We also show that for genes with low transcription rates, the size of protein noise has a strong dependence on the replication time, it is almost independent of cell cycle variability for lineage measurements, and increases with cell cycle variability for population snapshot measurements.

**5. [Intercellular Variability in Protein Levels from Stochastic Expression and Noisy Cell Cycle Processes](https://openalex.org/W2517303441)**

> Since proteins half-lives can be comparable to the cell-cycle length, randomness in cell-division times generates additional intercellular variability in protein levels.

**6. [Intercellular Variability in Protein Levels from Stochastic Expression and Noisy Cell Cycle Processes](https://openalex.org/W2517303441)**

> These formulas reveal that random cell-division times not only generate additional extrinsic noise, but also critically affect the mean protein copy numbers and intrinsic noise components.

**7. [Concentration fluctuations in growing and dividing cells: Insights into the emergence of concentration homeostasis](https://openalex.org/W4301181120)**

> We find that (i) the conditions necessary to suppress cell division-induced concentration oscillations are difficult to achieve; (ii) mRNA concentration and number distributions can have different number of modes; (iii) two-layer size control strategies such as sizer-timer or adder-timer are ideal because they maintain constant mean concentrations whilst minimising concentration noise; (iv) accurate concentration homeostasis requires a fine tuning of dosage compensation, replication timing, and size-dependent gene expression; (v) deviations from perfect concentration homeostasis show up as deviations of the concentration distribution from a gamma distribution.
