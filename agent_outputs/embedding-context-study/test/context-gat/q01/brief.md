# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.” [W2474891805](https://openalex.org/W2474891805)

“Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.” [W2474891805](https://openalex.org/W2474891805)

“Specifically, we develop an inverse-consistent constraint to encourage that a pair of images are symmetrically deformed toward one another, until both warped images are matched.” [W2890374903](https://openalex.org/W2890374903)

“The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.” [W2890374903](https://openalex.org/W2890374903)

## Research directions

Compare develop an inverse-consistent constraint with no supervision, measuring encouraging the diffeomoprhic property of the transformation. [W2890374903](https://openalex.org/W2890374903)

Compare use a conditional variational autoencoder network with no anatomical constraints, measuring constrain transformations to be symmetric and diffeomorphic. [W2904555209](https://openalex.org/W2904555209)

## Open questions

- How does the inverse-consistent constraint affect the registration accuracy in cases with anatomical ambiguities?
- What is the impact of using isotropic Total Variation regularization in the presence of non-smooth displacement fields?

## Source excerpts

**1. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.

**2. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.

**3. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.

**4. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> We argue that such labels are more reliable and practical to obtain for reference sets of image pairs than voxel-level correspondence.

**5. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> Typical anatomical labels of interest may include solid organs, vessels, ducts, structure boundaries and other subject-specific ad hoc landmarks.

**6. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> Tikhonov regularization (squared l2 -norm) is unable to correctly represent non-smooth displacement fields, that can, for example, occur at sliding interfaces in the thorax and abdomen in image time-series during respiration.

**7. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> In this paper, isotropic Total Variation (TV) regularization is used to enable accurate registration near such interfaces.

**8. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> Specifically, we develop an inverse-consistent constraint to encourage that a pair of images are symmetrically deformed toward one another, until both warped images are matched.

**9. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**10. [Unsupervised MR-to-CT Synthesis Using Structure-Constrained CycleGAN](https://openalex.org/W3048439504)**

> We also show that an approximate affine pre-registration for unpaired training data can improve synthesis results.

**11. [Unsupervised MR-to-CT Synthesis Using Structure-Constrained CycleGAN](https://openalex.org/W3048439504)**

> This means that anatomical geometry can be shifted in the synthetic CT images, clearly a highly undesirable outcome in the given application.

**12. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> SAM generates semantic embeddings for each image pixel that describes its anatomical location or body part.

**13. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> A coarse-to-fine strategy ensures both global and local anatomical information are encoded.
