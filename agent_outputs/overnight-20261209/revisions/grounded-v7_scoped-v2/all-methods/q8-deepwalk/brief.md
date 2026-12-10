# How do microscopy pipelines link individual cells over time when objects overlap or divide?

## Findings

“Uniquely, it also supports the inference of a unified latent time across the transcriptome.” [W4308484211](https://openalex.org/W4308484211)

“With ten datasets, we demonstrate that UniTVelo returns the expected trajectory in different biological systems, including hematopoietic differentiation and those even with weak kinetics or complex branches.” [W4308484211](https://openalex.org/W4308484211)

“Here, we present a framework that overcomes these limitations: experimentally, we developed sci-FATE2, an optimized method for metabolic labeling with increased data quality, which we used to profile 45,000 embryonic stem (ES) cells differentiating into neural tube identities.” [W4396916132](https://openalex.org/W4396916132)

“Computationally, we developed a two-stage framework for dynamical modeling: VelvetVAE, a variational autoencoder (VAE) for velocity inference that outperforms all other tools tested, and VelvetSDE, a neural stochastic differential equation (nSDE) framework for simulating trajectory distributions.” [W4396916132](https://openalex.org/W4396916132)

“However, existing RNA velocity methods are limited by the batch effect because they cannot directly correct for batch effects in the input data, which comprises spliced and unspliced matrices in a proportional relationship.” [W4405525278](https://openalex.org/W4405525278)

## Research directions

Compare UniTVelo with other RNA velocity methods, measuring temporal unified RNA velocity and trajectory inference across different biological systems, including hematopoietic differentiation and stem. [W4308484211](https://openalex.org/W4308484211)

Compare RNA velocity estimation based on multibatch network with existing RNA velocity methods, measuring accurate RNA velocity estimation and lineage tracing in batch scRNA-seq data. [W4405525278](https://openalex.org/W4405525278)

## Open questions

- How does the temporal unified RNA velocity in UniTVelo affect the trajectory inference across different biological systems?
- What are the limitations of RNA velocity estimation based on multibatch network in handling batch effects?

## Source excerpts

**1. [CoSpar identifies early cell fate biases from single-cell transcriptomic and lineage information](https://openalex.org/W4213289544)**

> In datasets representing hematopoiesis, reprogramming, and directed differentiation, CoSpar identifies fate biases not previously detected, predicting transcription factors and receptors implicated in fate choice.

**2. [CoSpar identifies early cell fate biases from single-cell transcriptomic and lineage information](https://openalex.org/W4213289544)**

> CoSpar is robust to severe down-sampling and dispersion of lineage data, which enables simpler, lower-cost experimental designs and requires less calibration.

**3. [LineageOT is a unified framework for lineage tracing and trajectory inference](https://openalex.org/W3193433935)**

> We find that lineage data helps disentangle complex state transitions with increased accuracy using fewer measured time points.

**4. [LineageOT is a unified framework for lineage tracing and trajectory inference](https://openalex.org/W3193433935)**

> Moreover, integrating lineage tracing with trajectory inference in this way could enable accurate reconstruction of developmental pathways that are impossible to recover with state-based methods alone.

**5. [Mapping transcriptomic vector fields of single cells](https://openalex.org/W4210575300)**

> We highlight dynamo's power to overcome fundamental limitations of conventional splicing-based RNA velocity analyses to enable accurate velocity estimations on a metabolically labeled human hematopoiesis scRNA-seq dataset.

**6. [Mapping transcriptomic vector fields of single cells](https://openalex.org/W4210575300)**

> Leveraging the least-action-path method, dynamo accurately predicts drivers of numerous hematopoietic transitions.

**7. [A relay velocity model infers cell-dependent RNA velocity](https://openalex.org/W4362521742)**

> Moreover, cellDancer provides cell-specific predictions of transcription, splicing and degradation rates, which we identify as potential indicators of cell fate in the mouse pancreas.

**8. [Pumping the brakes on RNA velocity by understanding and interpreting RNA velocity estimates](https://openalex.org/W4387966382)**

> We conclude the transition probability method for mapping velocity estimates onto an embedding is effectively interpolating in the embedding space.

**9. [Pumping the brakes on RNA velocity by understanding and interpreting RNA velocity estimates](https://openalex.org/W4387966382)**

> Our findings reveal a significant dependence of the RNA velocity workflow on smoothing via the k-nearest-neighbors (k-NN) graph of the observed data.

**10. [Inferring single-cell transcriptomic dynamics with structured latent gene expression dynamics](https://openalex.org/W4386709519)**

> LatentVelo infers a latent regulatory state that controls the dynamics of an individual cell to model multiple lineages.

**11. [Inferring single-cell transcriptomic dynamics with structured latent gene expression dynamics](https://openalex.org/W4386709519)**

> LatentVelo embeds cells into a latent space with a variational autoencoder and models differentiation dynamics on this "dynamics-based" latent space with neural ordinary differential equations.

**12. [UniTVelo: temporally unified RNA velocity reinforces single-cell trajectory inference](https://openalex.org/W4308484211)**

> Uniquely, it also supports the inference of a unified latent time across the transcriptome.

**13. [UniTVelo: temporally unified RNA velocity reinforces single-cell trajectory inference](https://openalex.org/W4308484211)**

> With ten datasets, we demonstrate that UniTVelo returns the expected trajectory in different biological systems, including hematopoietic differentiation and those even with weak kinetics or complex branches.

**14. [Reconstructing developmental trajectories using latent dynamical systems and time-resolved transcriptomics](https://openalex.org/W4396916132)**

> Here, we present a framework that overcomes these limitations: experimentally, we developed sci-FATE2, an optimized method for metabolic labeling with increased data quality, which we used to profile 45,000 embryonic stem (ES) cells differentiating into neural tube identities.

**15. [Reconstructing developmental trajectories using latent dynamical systems and time-resolved transcriptomics](https://openalex.org/W4396916132)**

> Computationally, we developed a two-stage framework for dynamical modeling: VelvetVAE, a variational autoencoder (VAE) for velocity inference that outperforms all other tools tested, and VelvetSDE, a neural stochastic differential equation (nSDE) framework for simulating trajectory distributions.

**16. [Well-TEMP-seq as a microwell-based strategy for massively parallel profiling of single-cell temporal RNA dynamics](https://openalex.org/W4323532563)**

> We anticipate that Well-TEMP-seq will be broadly applicable to unveil the dynamics of single-cell gene expression in diverse biological processes.

**17. [Towards reliable quantification of cell state velocities](https://openalex.org/W4297457603)**

> A few years ago, it was proposed to use the simultaneous quantification of unspliced and spliced messenger RNA (mRNA) to add a temporal dimension to high-throughput snapshots of single cell RNA sequencing data.

**18. [Towards reliable quantification of cell state velocities](https://openalex.org/W4297457603)**

> However, current methods for inferring cell state velocities from such data (known as RNA velocities) are afflicted by several theoretical and computational problems, hindering realistic and reliable velocity estimation.

**19. [Dyna-vivo-seq unveils cellular RNA dynamics during acute kidney injury via in vivo metabolic RNA labeling-based scRNA-seq](https://openalex.org/W4404375900)**

> Leveraging new RNAs, we discern two distinct high and low metabolic labeling populations among proximal tubular (PT) cells.

**20. [Dyna-vivo-seq unveils cellular RNA dynamics during acute kidney injury via in vivo metabolic RNA labeling-based scRNA-seq](https://openalex.org/W4404375900)**

> Dyna-vivo-seq provides a powerful tool for the characterization of dynamic transcriptome at the single-cell level in living organism and holds great promise for biomedical applications.

**21. [Spatial transition tensor of single cells](https://openalex.org/W4396958447)**

> By learning a four-dimensional transition tensor and spatial-constrained random walk, STT reconstructs cell-state-specific dynamics and spatial state transitions via both short-time local tensor streamlines between cells and long-time transition paths among attractors.

**22. [Coordinated changes in gene expression kinetics underlie both mouse and human erythroid maturation](https://openalex.org/W3182034091)**

> RESULTS: Intriguingly, RNA velocity correctly identifies epiblast cells as the starting point, but several trajectory predictions at later stages are inconsistent with both real-time ordering and existing knowledge.

**23. [Coordinated changes in gene expression kinetics underlie both mouse and human erythroid maturation](https://openalex.org/W3182034091)**

> Investigating the underlying causes reveals a group of genes with a coordinated step-change in transcription, thus violating the assumptions behind current velocity analysis suites, which do not accommodate time-dependent changes in expression dynamics.

**24. [NASC-seq monitors RNA synthesis in single cells](https://openalex.org/W2960720433)**

> Here, we develop new transcriptome alkylation-dependent single-cell RNA sequencing (NASC-seq), to monitor newly synthesised and pre-existing RNA simultaneously in single cells.

**25. [NASC-seq monitors RNA synthesis in single cells](https://openalex.org/W2960720433)**

> Monitoring RNA synthesis during Jurkat T-cell activation with NASC-seq reveals both rapidly up- and down-regulated genes, and that induced genes are almost exclusively detected as newly transcribed.

**26. [Accurate RNA velocity estimation based on multibatch network reveals complex lineage in batch scRNA-seq data](https://openalex.org/W4405525278)**

> However, existing RNA velocity methods are limited by the batch effect because they cannot directly correct for batch effects in the input data, which comprises spliced and unspliced matrices in a proportional relationship.

**27. [Accurate RNA velocity estimation based on multibatch network reveals complex lineage in batch scRNA-seq data](https://openalex.org/W4405525278)**

> This strategy overcomes the limitations of existing methods that are affected by the batch effect.

**28. [TFvelo: gene regulation inspired RNA velocity estimation](https://openalex.org/W4391837732)**

> Motivated by the idea that RNA velocity could be driven by the transcriptional regulation, we propose TFvelo, which expands RNA velocity concept to various single-cell datasets without relying on splicing information, by introducing gene regulatory information.

**29. [TFvelo: gene regulation inspired RNA velocity estimation](https://openalex.org/W4391837732)**

> Our experiments on synthetic data and multiple scRNA-Seq datasets show that TFvelo can accurately fit genes dynamics on phase portraits, and effectively infer cell pseudo-time and trajectory from RNA abundance data.
