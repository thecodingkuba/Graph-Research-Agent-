# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.” [W2474891805](https://openalex.org/W2474891805)

“Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.” [W2474891805](https://openalex.org/W2474891805)

“Specifically, we develop an inverse-consistent constraint to encourage that a pair of images are symmetrically deformed toward one another, until both warped images are matched.” [W2890374903](https://openalex.org/W2890374903)

“In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.” [W2904555209](https://openalex.org/W2904555209)

“The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.” [W2890374903](https://openalex.org/W2890374903)

## Research directions

Compare inverse-consistent constraint with no supervision, measuring symmetrically deformed images matched. [W2890374903](https://openalex.org/W2890374903)

Compare conditional variational autoencoder network with no anatomical constraints, measuring symmetric and diffeomorphic transformations. [W2904555209](https://openalex.org/W2904555209)

## Open questions

- How does the use of inverse-consistent constraint affect the accuracy of symmetrically deformed images?
- What is the impact of incorporating anatomical constraints on the estimation of rigid motion of the skull?

## Source excerpts

**1. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.

**2. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.

**3. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.

**4. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> Specifically, we develop an inverse-consistent constraint to encourage that a pair of images are symmetrically deformed toward one another, until both warped images are matched.

**5. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**6. [Template Matching Advances and Applications in Image Analysis](https://openalex.org/W2952145062)**

> Combining a template matching technique such as normalized cross-correlation or dice coefficient with a robust decision-making algorithm yields a significant improvement in the accuracy rate for object detection and recognition.

**7. [Template Matching Advances and Applications in Image Analysis](https://openalex.org/W2952145062)**

> In general, although template matching methods have restrictions which limit their application, they are recommended for use with other object recognition methods as pre- or post-processing steps.

**8. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> This limits the development of registration methods, the adoption of research advances into practice, and a fair benchmark across competing approaches.

**9. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> The Learn2Reg challenge addresses these limitations by providing a multi-task medical image registration data set for comprehensive characterisation of deformable registration algorithms.

**10. [Optimization and comparative evaluation of nonlinear deformation algorithms for atlas-based segmentation of DBS target nuclei](https://openalex.org/W2893439962)**

> In contrast, for clinical applications such as functional neurosurgery and deep brain stimulation (DBS), proper alignment of subcortical structures between template and individual space is important.

**11. [Unsupervised MR-to-CT Synthesis Using Structure-Constrained CycleGAN](https://openalex.org/W3048439504)**

> We also show that an approximate affine pre-registration for unpaired training data can improve synthesis results.

**12. [Unsupervised MR-to-CT Synthesis Using Structure-Constrained CycleGAN](https://openalex.org/W3048439504)**

> This means that anatomical geometry can be shifted in the synthetic CT images, clearly a highly undesirable outcome in the given application.

**13. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> We argue that such labels are more reliable and practical to obtain for reference sets of image pairs than voxel-level correspondence.

**14. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> Typical anatomical labels of interest may include solid organs, vessels, ducts, structure boundaries and other subject-specific ad hoc landmarks.
