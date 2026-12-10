# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“In this paper, we propose a novel end-to-end dual-stream unsupervised framework, named TransMatch, where each image is fed into a separate stream branch, and each branch performs feature extraction independently.” [W4381597786](https://openalex.org/W4381597786)

“This means that anatomical geometry can be shifted in the synthetic CT images, clearly a highly undesirable outcome in the given application.” [W3048439504](https://openalex.org/W3048439504)

“The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.” [W2890374903](https://openalex.org/W2890374903)

“RESULTS: The results suggest that DEEDS yielded the best registration performance.” [W2413073178](https://openalex.org/W2413073178)

“Retrospectively, corresponding anatomical landmarks were identified across US images of different surgical stages, and between MRI and US, and can be used to validate image registration algorithms.” [W2605130824](https://openalex.org/W2605130824)

## Research directions

Compare Design an inverse-consistent deep network (ICNet) for unsupervised deformable image registration with Supervised deformable image registration methods, measuring Improved registration accuracy and diffeomorphism preservation without supervision. [W2890374903](https://openalex.org/W2890374903)

Compare Apply isotropic Total Variation (TV) regularization in parametric image registration with Isotropic Total Variation (TV) regularization without regularization, measuring Accurate registration near interfaces, such as sliding interfaces in the thorax and abdomen during respiration. [W2605130824](https://openalex.org/W2605130824)

## Open questions

- What is the impact of anatomical constraints on the accuracy of deformable registration in medical imaging?
- How does the choice of registration method affect the quality of landmark identification in clinical databases?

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

**10. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.

**11. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.

**12. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> To this end, we propose an Inverse-Consistent deep Network (ICNet) for unsupervised deformable image registration.

**13. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**14. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> We argue that such labels are more reliable and practical to obtain for reference sets of image pairs than voxel-level correspondence.

**15. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> Typical anatomical labels of interest may include solid organs, vessels, ducts, structure boundaries and other subject-specific ad hoc landmarks.

**16. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> Being able to reliably locate the same anatomical structure across varying images is a fundamental task in medical image analysis.

**17. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> To produce such embeddings, we propose a pixel-level contrastive learning framework.

**18. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> In head MR images, the brain is registered to a labeled atlas with an average Dice coefficient of 92%, outperforming registration from mutual information as well as an existing 3D SIFT implementation.

**19. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> In abdominal CT images, the spine is registered with an average error of 4.82 mm.

**20. [Optimization and comparative evaluation of nonlinear deformation algorithms for atlas-based segmentation of DBS target nuclei](https://openalex.org/W2893439962)**

> In contrast, for clinical applications such as functional neurosurgery and deep brain stimulation (DBS), proper alignment of subcortical structures between template and individual space is important.

**21. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> However, due to the overall low DSC values, and substantial portion of low-performing outliers, great care must be taken when image registration is used for local interpretation of abdominal CT.

**22. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> RESULTS: The results suggest that DEEDS yielded the best registration performance.

**23. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> Tikhonov regularization (squared l2 -norm) is unable to correctly represent non-smooth displacement fields, that can, for example, occur at sliding interfaces in the thorax and abdomen in image time-series during respiration.

**24. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> In this paper, isotropic Total Variation (TV) regularization is used to enable accurate registration near such interfaces.

**25. [REtroSpective Evaluation of Cerebral Tumors (RESECT): A clinical database of pre-operative MRI and intra-operative ultrasound in low-grade glioma surgeries](https://openalex.org/W2605130824)**

> Retrospectively, corresponding anatomical landmarks were identified across US images of different surgical stages, and between MRI and US, and can be used to validate image registration algorithms.

**26. [REtroSpective Evaluation of Cerebral Tumors (RESECT): A clinical database of pre-operative MRI and intra-operative ultrasound in low-grade glioma surgeries](https://openalex.org/W2605130824)**

> Quality of landmark identification was assessed with intra- and inter-rater variability.
