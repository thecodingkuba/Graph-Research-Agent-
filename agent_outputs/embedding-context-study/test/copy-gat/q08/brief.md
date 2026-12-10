# How do microscopy pipelines link individual cells over time when objects overlap or divide?

## Findings

“RESULTS: To overcome this challenge, we enhanced a microfluidic cell-culture device and developed an image analysis pipeline for robust lineage reconstruction.” [W2588998333](https://openalex.org/W2588998333)

“We present TrajectoryNet, which controls the continuous paths taken between distributions to produce dynamic optimal transport.” [W3006560095](https://openalex.org/W3006560095)

“Finally, we benchmarked computational methods of dynamic inference from single-cell snapshots, showing that fate choice occurs earlier than is detected by state-of the-art algorithms and that cells progress steadily through pseudotime with precise and consistent dynamics.” [W3002219094](https://openalex.org/W3002219094)

“We derive analytical formulas for the total noise in protein levels when the cell-cycle duration follows a general class of probability distributions.” [W2517303441](https://openalex.org/W2517303441)

“These formulas reveal that random cell-division times not only generate additional extrinsic noise, but also critically affect the mean protein copy numbers and intrinsic noise components.” [W2517303441](https://openalex.org/W2517303441)

## Research directions

Compare Developing a Bayesian phylogenetic framework-time-scaled developmental trees (TiDeTree) with State-of-the-art algorithms, measuring Earlier detection of fate choice and precise dynamics of cell progression. [W3006800618](https://openalex.org/W3006800618) [W4385971475](https://openalex.org/W4385971475)

Compare TrajectoryNet: A Dynamic Optimal Transport Network for Modeling Cellular Dynamics with State-of-the-art methods, measuring Dynamic optimal transport for modeling cellular dynamics. [W3006560095](https://openalex.org/W3006560095)

## Open questions

- What is the impact of cell division times on the mean protein copy numbers and intrinsic noise components?
- How do combinatorial multi-furcation dynamics affect the transcriptional dynamics of single cells?

## Source excerpts

**1. [Long-term microfluidic tracking of coccoid cyanobacterial cells reveals robust control of division timing](https://openalex.org/W2588998333)**

> RESULTS: To overcome this challenge, we enhanced a microfluidic cell-culture device and developed an image analysis pipeline for robust lineage reconstruction.

**2. [Toward a mathematical theory of trajectory inference](https://openalex.org/W4391333047)**

> The method we develop, Global Waddington-OT (gWOT), boils down to a smooth convex optimization problem posed globally over all time-points involving entropy-regularized optimal transport.

**3. [Toward a mathematical theory of trajectory inference](https://openalex.org/W4391333047)**

> We prove that for a class of stochastic processes it is possible to recover the ground truth trajectories from limited samples of the temporal marginals at each time-point, and provide an efficient algorithm to do so in practice.

**4. [TiDeTree: a Bayesian phylogenetic framework to estimate single-cell trees and population dynamic parameters from genetic lineage tracing data](https://openalex.org/W4308732938)**

> We developed a Bayesian phylogenetic framework-time-scaled developmental trees (TiDeTree)-that uses lineage recorder data to estimate time-scaled single-cell trees.

**5. [TiDeTree: a Bayesian phylogenetic framework to estimate single-cell trees and population dynamic parameters from genetic lineage tracing data](https://openalex.org/W4308732938)**

> By implementing TiDeTree within BEAST 2, we enable joint inference of the time-scaled trees and the cell population dynamics.

**6. [TrajectoryNet: A Dynamic Optimal Transport Network for Modeling Cellular Dynamics](https://openalex.org/W3006560095)**

> We present TrajectoryNet, which controls the continuous paths taken between distributions to produce dynamic optimal transport.

**7. [Lineage tracing on transcriptional landscapes links state to fate during differentiation](https://openalex.org/W3002219094)**

> Finally, we benchmarked computational methods of dynamic inference from single-cell snapshots, showing that fate choice occurs earlier than is detected by state-of the-art algorithms and that cells progress steadily through pseudotime with precise and consistent dynamics.

**8. [Shaping bacterial population behavior through computer-interfaced control of individual cells](https://openalex.org/W2767587403)**

> Investigating such behavior in detail requires measuring and controlling populations at the single-cell level alongside precisely specified interactions and environmental characteristics.

**9. [Shaping bacterial population behavior through computer-interfaced control of individual cells](https://openalex.org/W2767587403)**

> Bacteria in groups vary individually, and interact with other bacteria and the environment to produce population-level patterns of gene expression.

**10. [Protein velocity and acceleration from single-cell multiomics experiments](https://openalex.org/W3006800618)**

> The analysis software is available as the protaccel Python package.

**11. [Organoid cell fate dynamics in space and time](https://openalex.org/W4385971475)**

> Here, we developed TypeTracker, which identifies cell fates by AI-enabled cell tracking and propagating end point fates back along the branched lineage trees.

**12. [A single-embryo, single-cell time-resolved model for mouse gastrulation](https://openalex.org/W3159883015)**

> Rapid transcriptional bifurcations characterize the commitment of early specialized node and blood cells.

**13. [A single-embryo, single-cell time-resolved model for mouse gastrulation](https://openalex.org/W3159883015)**

> However, for most lineages, we observe combinatorial multi-furcation dynamics rather than hierarchical transcriptional transitions.

**14. [Spatially coordinated dynamic gene transcription in living pituitary tissue](https://openalex.org/W2260034029)**

> We integrated live-cell imaging data with statistical modelling for quantitative real-time estimation of the timing of switching between transcriptional states across a whole tissue.

**15. [Spatially coordinated dynamic gene transcription in living pituitary tissue](https://openalex.org/W2260034029)**

> Our findings identify how heterogeneous transcriptional dynamics of single cells may contribute to overall tissue behaviour.

**16. [Intercellular Variability in Protein Levels from Stochastic Expression and Noisy Cell Cycle Processes](https://openalex.org/W2517303441)**

> We derive analytical formulas for the total noise in protein levels when the cell-cycle duration follows a general class of probability distributions.

**17. [Intercellular Variability in Protein Levels from Stochastic Expression and Noisy Cell Cycle Processes](https://openalex.org/W2517303441)**

> These formulas reveal that random cell-division times not only generate additional extrinsic noise, but also critically affect the mean protein copy numbers and intrinsic noise components.

**18. [Frequency Domain Analysis of Fluctuations of mRNA and Protein Copy Numbers within a Cell Lineage: Theory and Experimental Validation](https://openalex.org/W3162248440)**

> Here we develop a theoretical approach that quantitatively links the frequency content of lineage data to subcellular dynamics.

**19. [Frequency Domain Analysis of Fluctuations of mRNA and Protein Copy Numbers within a Cell Lineage: Theory and Experimental Validation](https://openalex.org/W3162248440)**

> We elucidate how the position, height, and width of the peaks in the power spectrum provide a distinctive fingerprint that encodes a wealth of information about mechanisms controlling transcription, translation, replication, degradation, bursting, promoter switching, cell cycle duration, cell division, gene dosage compensation, and cell-size homeostasis.

**20. [Exact solution of stochastic gene expression models with bursting, cell cycle and replication dynamics](https://openalex.org/W2994626354)**

> We derive the exact stationary solution of the chemical master equation describing bursty protein dynamics, binomial partitioning at mitosis, age-dependent transcription dynamics including replication, and random interdivision times sampled from Erlang or more general distributions; the solution is different for single lineage and population snapshot settings.

**21. [Exact solution of stochastic gene expression models with bursting, cell cycle and replication dynamics](https://openalex.org/W2994626354)**

> We show that protein distributions are well approximated by the solution of implicit models (a negative binomial) when the mean number of mRNAs produced per cycle is low and the cell cycle length variability is large.
