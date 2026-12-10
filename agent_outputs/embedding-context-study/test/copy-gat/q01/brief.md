# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“Our method promises to speed up medical image analysis and processing pipelines, while facilitating novel directions in learning-based registration and its applications.” [W2891631795](https://openalex.org/W2891631795)

“RESULTS: The results suggest that DEEDS yielded the best registration performance.” [W2413073178](https://openalex.org/W2413073178)

## Research directions

Compare VoxelMorph with DEEDS, measuring improved registration performance. [W2413073178](https://openalex.org/W2413073178)

Compare Isotropic Total Variation Regularization with Tikhonov regularization, measuring accurate registration near interfaces. [W2520815785](https://openalex.org/W2520815785)

## Open questions

- How does VoxelMorph's learning-based framework improve deformable registration compared to traditional methods?
- What specific anatomical constraints are incorporated in the Isotropic Total Variation Regularization method to improve registration accuracy?

## Source excerpts

**1. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> In this paper, we propose a novel end-to-end dual-stream unsupervised framework, named TransMatch, where each image is fed into a separate stream branch, and each branch performs feature extraction independently.

**2. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Then, we implement explicit multilevel feature matching between image pairs via the query-key matching idea of the self-attention mechanism in the Transformer model.

**3. [IC‐P‐174: Fast Automatic Segmentation of Hippocampal Subfields and Medial Temporal Lobe Subregions In 3 Tesla and 7 Tesla T2‐Weighted MRI](https://openalex.org/W2538104690)**

> ASHS uses deformable registration (Avants et al., 2008) to warp 20-30 expert-labeled example scans called atlases to a new subject’s T2w MRI scan, and combines the deformed segmentations using intelligent label fusion.

**4. [IC‐P‐174: Fast Automatic Segmentation of Hippocampal Subfields and Medial Temporal Lobe Subregions In 3 Tesla and 7 Tesla T2‐Weighted MRI](https://openalex.org/W2538104690)**

> We optimized the registration in ASHS using separable one-dimensional algorithms for computing the normalized cross-correlation metric of image similarity, as well as approximate deformation field regularization.

**5. [Unsupervised MR-to-CT Synthesis Using Structure-Constrained CycleGAN](https://openalex.org/W3048439504)**

> We also show that an approximate affine pre-registration for unpaired training data can improve synthesis results.

**6. [Unsupervised MR-to-CT Synthesis Using Structure-Constrained CycleGAN](https://openalex.org/W3048439504)**

> This means that anatomical geometry can be shifted in the synthetic CT images, clearly a highly undesirable outcome in the given application.

**7. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.

**8. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> We present VoxelMorph, a fast learning-based framework for deformable, pairwise medical image registration.

**9. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> Our method promises to speed up medical image analysis and processing pipelines, while facilitating novel directions in learning-based registration and its applications.

**10. [Optimization and comparative evaluation of nonlinear deformation algorithms for atlas-based segmentation of DBS target nuclei](https://openalex.org/W2893439962)**

> In contrast, for clinical applications such as functional neurosurgery and deep brain stimulation (DBS), proper alignment of subcortical structures between template and individual space is important.

**11. [Optimization and comparative evaluation of nonlinear deformation algorithms for atlas-based segmentation of DBS target nuclei](https://openalex.org/W2893439962)**

> Nonlinear registration of individual brain MRI scans to standard brain templates is common practice in neuroimaging and multiple registration algorithms have been developed and refined over the last 20 years.

**12. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> However, due to the overall low DSC values, and substantial portion of low-performing outliers, great care must be taken when image registration is used for local interpretation of abdominal CT.

**13. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> RESULTS: The results suggest that DEEDS yielded the best registration performance.

**14. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> Tikhonov regularization (squared l2 -norm) is unable to correctly represent non-smooth displacement fields, that can, for example, occur at sliding interfaces in the thorax and abdomen in image time-series during respiration.

**15. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> In this paper, isotropic Total Variation (TV) regularization is used to enable accurate registration near such interfaces.

**16. [FLASH: Fast Landmark Aligned Spherical Harmonic Parameterization for Genus-0 Closed Brain Surfaces](https://openalex.org/W2064809245)**

> Landmark-matching registration that matches anatomical features, called the sulcal landmarks, is often required to obtain a meaningful 1-1 correspondence between brain surfaces.

**17. [FLASH: Fast Landmark Aligned Spherical Harmonic Parameterization for Genus-0 Closed Brain Surfaces](https://openalex.org/W2064809245)**

> This is commonly done by parameterizing the surface onto a simple parameter domain, such as the unit sphere, in which the sulcal landmarks are consistently aligned.

**18. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.

**19. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.
