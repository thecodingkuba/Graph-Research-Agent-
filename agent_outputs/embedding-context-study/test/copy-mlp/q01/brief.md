# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“In this paper, we propose a novel end-to-end dual-stream unsupervised framework, named TransMatch, where each image is fed into a separate stream branch, and each branch performs feature extraction independently.” [W4381597786](https://openalex.org/W4381597786)

“This means that anatomical geometry can be shifted in the synthetic CT images, clearly a highly undesirable outcome in the given application.” [W3048439504](https://openalex.org/W3048439504)

“RESULTS: The results suggest that DEEDS yielded the best registration performance.” [W2413073178](https://openalex.org/W2413073178)

## Research directions

Compare Use approximate affine pre-registration to shift anatomical geometry in synthetic CT images with No pre-registration or use of approximate affine pre-registration, measuring Anatomical geometry shift in synthetic CT images, improving synthesis results and avoiding undesirable outcomes in the given application of. [W2538104690](https://openalex.org/W2538104690) [W2413073178](https://openalex.org/W2413073178)

Compare Use isotropic Total Variation (TV) regularization to enable accurate registration near interfaces with Tikhonov regularization (squared l2 -norm), measuring Accurate registration near interfaces, enabling correct representation of non-smooth displacement fields. [W2520815785](https://openalex.org/W2520815785)

## Open questions

- How does the choice of anatomical landmarks affect the accuracy of landmark identification in image registration?
- What is the impact of using weakly-supervised convolutional neural networks for multimodal image registration compared to voxel-level correspondence?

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

**7. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> However, due to the overall low DSC values, and substantial portion of low-performing outliers, great care must be taken when image registration is used for local interpretation of abdominal CT.

**8. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> RESULTS: The results suggest that DEEDS yielded the best registration performance.

**9. [REtroSpective Evaluation of Cerebral Tumors (RESECT): A clinical database of pre-operative MRI and intra-operative ultrasound in low-grade glioma surgeries](https://openalex.org/W2605130824)**

> Retrospectively, corresponding anatomical landmarks were identified across US images of different surgical stages, and between MRI and US, and can be used to validate image registration algorithms.

**10. [REtroSpective Evaluation of Cerebral Tumors (RESECT): A clinical database of pre-operative MRI and intra-operative ultrasound in low-grade glioma surgeries](https://openalex.org/W2605130824)**

> Quality of landmark identification was assessed with intra- and inter-rater variability.

**11. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.

**12. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.

**13. [Optimization and comparative evaluation of nonlinear deformation algorithms for atlas-based segmentation of DBS target nuclei](https://openalex.org/W2893439962)**

> In contrast, for clinical applications such as functional neurosurgery and deep brain stimulation (DBS), proper alignment of subcortical structures between template and individual space is important.

**14. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> We argue that such labels are more reliable and practical to obtain for reference sets of image pairs than voxel-level correspondence.

**15. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> Typical anatomical labels of interest may include solid organs, vessels, ducts, structure boundaries and other subject-specific ad hoc landmarks.

**16. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> Tikhonov regularization (squared l2 -norm) is unable to correctly represent non-smooth displacement fields, that can, for example, occur at sliding interfaces in the thorax and abdomen in image time-series during respiration.

**17. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> In this paper, isotropic Total Variation (TV) regularization is used to enable accurate registration near such interfaces.
