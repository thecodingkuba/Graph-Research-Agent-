# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“It enables to compare deformations, to generate normal or pathological deformations for any new image, or to transport deformations from one image pair to any other image.” [W2904555209](https://openalex.org/W2904555209)

“Our method promises to speed up medical image analysis and processing pipelines, while facilitating novel directions in learning-based registration and its applications.” [W2891631795](https://openalex.org/W2891631795)

“In this paper, we propose a structure-constrained cycleGAN for unsupervised MR-to-CT synthesis by defining an extra structure-consistency loss based on the modality independent neighborhood descriptor.” [W3048439504](https://openalex.org/W3048439504)

“We also utilize a spectral normalization technique to stabilize the training process and a self-attention module to model the long-range spatial dependencies in the synthetic images.” [W3048439504](https://openalex.org/W3048439504)

“Tikhonov regularization (squared l2 -norm) is unable to correctly represent non-smooth displacement fields, that can, for example, occur at sliding interfaces in the thorax and abdomen in image time-series during respiration.” [W2520815785](https://openalex.org/W2520815785)

## Research directions

Compare Learn2Reg with other registration methods, measuring improved registration accuracy and efficiency across various anatomies and modalities. [W2904555209](https://openalex.org/W2904555209) [W4200630926](https://openalex.org/W4200630926)

Compare VoxelMorph with traditional registration methods, measuring faster and more accurate deformable registration. [W2891631795](https://openalex.org/W2891631795)

## Open questions

- How does the structure-consistency loss in the structure-constrained cycleGAN contribute to the unsupervised MR-to-CT synthesis?
- What is the impact of isotropic Total Variation regularization on the accuracy of registration near interfaces in thorax and abdomen?

## Source excerpts

**1. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> It enables to compare deformations, to generate normal or pathological deformations for any new image, or to transport deformations from one image pair to any other image.

**2. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> We also present a formulation that includes spatial regularization such as the diffusion-based filters.

**3. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> This limits the development of registration methods, the adoption of research advances into practice, and a fair benchmark across competing approaches.

**4. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> Learn2Reg covers a wide range of anatomies (brain, abdomen, and thorax), modalities (ultrasound, CT, MR), availability of annotations, as well as intra- and inter-patient registration evaluation.

**5. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> We present VoxelMorph, a fast learning-based framework for deformable, pairwise medical image registration.

**6. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> Our method promises to speed up medical image analysis and processing pipelines, while facilitating novel directions in learning-based registration and its applications.

**7. [Unsupervised MR-to-CT Synthesis Using Structure-Constrained CycleGAN](https://openalex.org/W3048439504)**

> In this paper, we propose a structure-constrained cycleGAN for unsupervised MR-to-CT synthesis by defining an extra structure-consistency loss based on the modality independent neighborhood descriptor.

**8. [Unsupervised MR-to-CT Synthesis Using Structure-Constrained CycleGAN](https://openalex.org/W3048439504)**

> We also utilize a spectral normalization technique to stabilize the training process and a self-attention module to model the long-range spatial dependencies in the synthetic images.

**9. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> Tikhonov regularization (squared l2 -norm) is unable to correctly represent non-smooth displacement fields, that can, for example, occur at sliding interfaces in the thorax and abdomen in image time-series during respiration.

**10. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> In this paper, isotropic Total Variation (TV) regularization is used to enable accurate registration near such interfaces.

**11. [Optimization and comparative evaluation of nonlinear deformation algorithms for atlas-based segmentation of DBS target nuclei](https://openalex.org/W2893439962)**

> In contrast, for clinical applications such as functional neurosurgery and deep brain stimulation (DBS), proper alignment of subcortical structures between template and individual space is important.

**12. [Optimization and comparative evaluation of nonlinear deformation algorithms for atlas-based segmentation of DBS target nuclei](https://openalex.org/W2893439962)**

> Nonlinear registration of individual brain MRI scans to standard brain templates is common practice in neuroimaging and multiple registration algorithms have been developed and refined over the last 20 years.

**13. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.
