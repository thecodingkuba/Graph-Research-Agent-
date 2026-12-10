# How do microscopy pipelines link individual cells over time when objects overlap or divide?

## Findings

“Here, we present a framework that overcomes these limitations: experimentally, we developed sci-FATE2, an optimized method for metabolic labeling with increased data quality, which we used to profile 45,000 embryonic stem (ES) cells differentiating into neural tube identities.” [W4396916132](https://openalex.org/W4396916132)

“Uniquely, it also supports the inference of a unified latent time across the transcriptome.” [W4308484211](https://openalex.org/W4308484211)

“Investigating the underlying causes reveals a group of genes with a coordinated step-change in transcription, thus violating the assumptions behind current velocity analysis suites, which do not accommodate time-dependent changes in expression dynamics.” [W3182034091](https://openalex.org/W3182034091)

“Moreover, cellDancer provides cell-specific predictions of transcription, splicing and degradation rates, which we identify as potential indicators of cell fate in the mouse pancreas.” [W4362521742](https://openalex.org/W4362521742)

“We highlight dynamo's power to overcome fundamental limitations of conventional splicing-based RNA velocity analyses to enable accurate velocity estimations on a metabolically labeled human hematopoiesis scRNA-seq dataset.” [W4210575300](https://openalex.org/W4210575300)

## Research directions

Compare PRESCIENT with control, measuring prediction of cell trajectories with interventions. [W3164448939](https://openalex.org/W3164448939)

Compare CellDancer with untreated cells, measuring cell fate in the mouse pancreas. [W4362521742](https://openalex.org/W4362521742)

## Open questions

- What are the underlying mechanisms of gene regulation during the cell cycle inferred from single-cell transcriptomics data?
- How can optimal transport analysis be applied to infer cellular trajectories from a single snapshot of a population in equilibrium?

## Source excerpts

**1. [Reconstructing developmental trajectories using latent dynamical systems and time-resolved transcriptomics](https://openalex.org/W4396916132)**

> Here, we present a framework that overcomes these limitations: experimentally, we developed sci-FATE2, an optimized method for metabolic labeling with increased data quality, which we used to profile 45,000 embryonic stem (ES) cells differentiating into neural tube identities.

**2. [Reconstructing developmental trajectories using latent dynamical systems and time-resolved transcriptomics](https://openalex.org/W4396916132)**

> Computationally, we developed a two-stage framework for dynamical modeling: VelvetVAE, a variational autoencoder (VAE) for velocity inference that outperforms all other tools tested, and VelvetSDE, a neural stochastic differential equation (nSDE) framework for simulating trajectory distributions.

**3. [Towards reliable quantification of cell state velocities](https://openalex.org/W4297457603)**

> However, current methods for inferring cell state velocities from such data (known as RNA velocities) are afflicted by several theoretical and computational problems, hindering realistic and reliable velocity estimation.

**4. [UniTVelo: temporally unified RNA velocity reinforces single-cell trajectory inference](https://openalex.org/W4308484211)**

> Uniquely, it also supports the inference of a unified latent time across the transcriptome.

**5. [Statistical inference with a manifold-constrained RNA velocity model uncovers cell cycle speed modulations](https://openalex.org/W4403948763)**

> Overall, VeloCycle expands the single-cell RNA sequencing analysis toolkit with a modular and statistically consistent RNA velocity inference framework.

**6. [Statistical inference with a manifold-constrained RNA velocity model uncovers cell cycle speed modulations](https://openalex.org/W4403948763)**

> Focusing on the cell cycle, we implement VeloCycle to study gene regulation dynamics on one-dimensional periodic manifolds and validate its ability to infer cell cycle periods using live imaging.

**7. [Coordinated changes in gene expression kinetics underlie both mouse and human erythroid maturation](https://openalex.org/W3182034091)**

> Investigating the underlying causes reveals a group of genes with a coordinated step-change in transcription, thus violating the assumptions behind current velocity analysis suites, which do not accommodate time-dependent changes in expression dynamics.

**8. [Coordinated changes in gene expression kinetics underlie both mouse and human erythroid maturation](https://openalex.org/W3182034091)**

> CONCLUSIONS: By identifying a limitation of the current velocity framework coupled with in vivo analysis of mutant cells, we reveal a coordinated step-change in gene expression kinetics during erythropoiesis, with likely implications for many other differentiation processes.

**9. [Generative modeling of single-cell time series with PRESCIENT enables prediction of cell trajectories with interventions](https://openalex.org/W3164448939)**

> PRESCIENT is able to accommodate complex perturbations of multiple genes, at different time points and from different starting cell populations, and is available at https://github.com/gifford-lab/prescient .

**10. [Generative modeling of single-cell time series with PRESCIENT enables prediction of cell trajectories with interventions](https://openalex.org/W3164448939)**

> We introduce PRESCIENT (Potential eneRgy undErlying Single Cell gradIENTs), a generative modeling framework that learns an underlying differentiation landscape from time-series scRNA-seq data.

**11. [A relay velocity model infers cell-dependent RNA velocity](https://openalex.org/W4362521742)**

> Moreover, cellDancer provides cell-specific predictions of transcription, splicing and degradation rates, which we identify as potential indicators of cell fate in the mouse pancreas.

**12. [Mapping transcriptomic vector fields of single cells](https://openalex.org/W4210575300)**

> Here, we introduce an analytical framework dynamo (https://github.com/aristoteleo/dynamo-release), which infers absolute RNA velocity, reconstructs continuous vector fields that predict cell fates, employs differential geometry to extract underlying regulations, and ultimately predicts optimal reprogramming paths and perturbation outcomes.

**13. [Mapping transcriptomic vector fields of single cells](https://openalex.org/W4210575300)**

> We highlight dynamo's power to overcome fundamental limitations of conventional splicing-based RNA velocity analyses to enable accurate velocity estimations on a metabolically labeled human hematopoiesis scRNA-seq dataset.

**14. [Spatial transition tensor of single cells](https://openalex.org/W4396958447)**

> The current lineage-inference methods either lack spatial dynamics for state transition or cannot capture different dynamics associated with multiple cell states and transition paths.

**15. [Spatial transition tensor of single cells](https://openalex.org/W4396958447)**

> By learning a four-dimensional transition tensor and spatial-constrained random walk, STT reconstructs cell-state-specific dynamics and spatial state transitions via both short-time local tensor streamlines between cells and long-time transition paths among attractors.

**16. [Reconstructing growth and dynamic trajectories from single-cell transcriptomics data](https://openalex.org/W4389166577)**

> Using three scRNA-seq datasets, we show the importance of growth in the temporal inference, TIGON's capability in reconstructing gene expression at unmeasured time points and its applications to temporal gene regulatory networks and cell-cell communication inference.

**17. [Fundamental limits on dynamic inference from single-cell snapshots](https://openalex.org/W2952840385)**

> However, all such attempts face a common limitation: for any measured distribution of cell states, there are multiple dynamics that could give rise to it, and by extension, multiple possibilities for underlying mechanisms of gene regulation.

**18. [Fundamental limits on dynamic inference from single-cell snapshots](https://openalex.org/W2952840385)**

> Cell state predictions from this analysis agree with HPC fate assays reported in several papers over the past two decades.

**19. [Toward a mathematical theory of trajectory inference](https://openalex.org/W4391333047)**

> This problem arises in the analysis of single-cell RNA-sequencing data, which provide high-dimensional measurements of cell states but cannot track the trajectories of the cells over time.

**20. [Dissecting transition cells from single-cell transcriptome data through multiscale stochastic dynamics](https://openalex.org/W3201535265)**

> To investigate cells with transient properties or mixed identities, we present MuTrans, a method based on multiscale reduction technique to identify the underlying stochastic dynamics that prescribes cell-fate transitions.

**21. [Dissecting transition cells from single-cell transcriptome data through multiscale stochastic dynamics](https://openalex.org/W3201535265)**

> In addition, MuTrans quantifies the likelihood of all possible transition trajectories between cell states using coarse-grained transition path theory.

**22. [Optimal transport analysis reveals trajectories in steady-state systems](https://openalex.org/W3215961257)**

> Our method, StationaryOT, is mathematically motivated in a natural way from the hypothesis of a Waddington's epigenetic landscape.

**23. [Optimal transport analysis reveals trajectories in steady-state systems](https://openalex.org/W3215961257)**

> We show that optimal transport analysis, a technique originally designed for analysing time-courses, may also be applied to infer cellular trajectories from a single snapshot of a population in equilibrium.

**24. [Inference of high-resolution trajectories in single-cell RNA-seq data by using RNA velocity](https://openalex.org/W3209211486)**

> CellPath overcomes the restrictions of TI methods that do not use RNA velocity information: it can find multiple high-resolution trajectories without constraints on the trajectory structure, and can automatically detect the direction of each trajectory path.

**25. [scEGOT: single-cell trajectory inference framework based on entropic Gaussian mixture optimal transport](https://openalex.org/W4405689242)**

> RESULTS: We present scEGOT, a comprehensive framework for single-cell trajectory inference, as a generative model with high interpretability and low computational cost.

**26. [scEGOT: single-cell trajectory inference framework based on entropic Gaussian mixture optimal transport](https://openalex.org/W4405689242)**

> Notably, not limited to scRNA-seq, scEGOT's versatility can extend to general single-cell data like scATAC-seq, and hence has the potential to revolutionize our understanding of such datasets and, thereby also, developmental biology.

**27. [Reconstructing cell cycle pseudo time-series via single-cell transcriptome data](https://openalex.org/W2625783081)**

> Here we develop a traveling salesman problem and hidden Markov model-based computational method named reCAT, to recover cell cycle along time for unsynchronized single-cell transcriptome data.

**28. [Reconstructing cell cycle pseudo time-series via single-cell transcriptome data](https://openalex.org/W2625783081)**

> Thus, reCAT shows the potential to elucidate diverse profiles of cell cycle, as well as other cyclic or circadian processes (e.g., in liver), on single-cell resolution.

**29. [Universal prediction of cell-cycle position using transfer learning](https://openalex.org/W4226455535)**

> The accuracy of tricycle compares favorably to gold-standard experimental assays, which generally require specialized measurements in specifically constructed in vitro systems.

**30. [Universal prediction of cell-cycle position using transfer learning](https://openalex.org/W4226455535)**

> Using internal controls which are available for any dataset, we show that tricycle predictions generalize to datasets with multiple cell types, across tissues, species, and even sequencing assays.

**31. [The transcriptome dynamics of single cells during the cell cycle](https://openalex.org/W3105727837)**

> We find in immortalized cell lines that cell cycle transcriptome dynamics occur largely independently from other cellular processes.
