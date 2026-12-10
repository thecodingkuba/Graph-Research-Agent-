# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“We argue that such labels are more reliable and practical to obtain for reference sets of image pairs than voxel-level correspondence.” [W2816936748](https://openalex.org/W2816936748)

“Typical anatomical labels of interest may include solid organs, vessels, ducts, structure boundaries and other subject-specific ad hoc landmarks.” [W2816936748](https://openalex.org/W2816936748)

“Tikhonov regularization (squared l2 -norm) is unable to correctly represent non-smooth displacement fields, that can, for example, occur at sliding interfaces in the thorax and abdomen in image time-series during respiration.” [W2520815785](https://openalex.org/W2520815785)

“In this paper, isotropic Total Variation (TV) regularization is used to enable accurate registration near such interfaces.” [W2520815785](https://openalex.org/W2520815785)

“To this end, we propose an Inverse-Consistent deep Network (ICNet) for unsupervised deformable image registration.” [W2890374903](https://openalex.org/W2890374903)

## Research directions

Compare Weakly-supervised convolutional neural networks for multimodal image registration with Tikhonov regularization (squared l2 -norm), measuring accurate registration near sliding interfaces in the thorax and abdomen during respiration. [W2474891805](https://openalex.org/W2474891805) [W2520815785](https://openalex.org/W2520815785)

Compare Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration with unsupervised deformable image registration, measuring diffeomorphic property of the transformation. [W2904555209](https://openalex.org/W2904555209) [W2890374903](https://openalex.org/W2890374903)

## Open questions

- How does the use of anatomical labels in SAM affect the accuracy of semantic embeddings?
- What is the impact of isotropic Total Variation regularization on the registration of non-smooth displacement fields?

## Source excerpts

**1. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.

**2. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.

**3. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> SAM generates semantic embeddings for each image pixel that describes its anatomical location or body part.

**4. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> A coarse-to-fine strategy ensures both global and local anatomical information are encoded.

**5. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> We argue that such labels are more reliable and practical to obtain for reference sets of image pairs than voxel-level correspondence.

**6. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> Typical anatomical labels of interest may include solid organs, vessels, ducts, structure boundaries and other subject-specific ad hoc landmarks.

**7. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> Tikhonov regularization (squared l2 -norm) is unable to correctly represent non-smooth displacement fields, that can, for example, occur at sliding interfaces in the thorax and abdomen in image time-series during respiration.

**8. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> In this paper, isotropic Total Variation (TV) regularization is used to enable accurate registration near such interfaces.

**9. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> It enables to compare deformations, to generate normal or pathological deformations for any new image, or to transport deformations from one image pair to any other image.

**10. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> We also present a formulation that includes spatial regularization such as the diffusion-based filters.

**11. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> To this end, we propose an Inverse-Consistent deep Network (ICNet) for unsupervised deformable image registration.

**12. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**13. [Optimization and comparative evaluation of nonlinear deformation algorithms for atlas-based segmentation of DBS target nuclei](https://openalex.org/W2893439962)**

> In contrast, for clinical applications such as functional neurosurgery and deep brain stimulation (DBS), proper alignment of subcortical structures between template and individual space is important.

**14. [FLASH: Fast Landmark Aligned Spherical Harmonic Parameterization for Genus-0 Closed Brain Surfaces](https://openalex.org/W2064809245)**

> Landmark-matching registration that matches anatomical features, called the sulcal landmarks, is often required to obtain a meaningful 1-1 correspondence between brain surfaces.

**15. [FLASH: Fast Landmark Aligned Spherical Harmonic Parameterization for Genus-0 Closed Brain Surfaces](https://openalex.org/W2064809245)**

> This approach is limited by the loss of bijectivity under large deformations and the slow computation.

**16. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> However, due to the overall low DSC values, and substantial portion of low-performing outliers, great care must be taken when image registration is used for local interpretation of abdominal CT.

**17. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> RESULTS: The results suggest that DEEDS yielded the best registration performance.

**18. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> Learn2Reg covers a wide range of anatomies (brain, abdomen, and thorax), modalities (ultrasound, CT, MR), availability of annotations, as well as intra- and inter-patient registration evaluation.
