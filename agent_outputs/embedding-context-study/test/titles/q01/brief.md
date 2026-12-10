# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.” [W2474891805](https://openalex.org/W2474891805)

“Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.” [W2474891805](https://openalex.org/W2474891805)

“Specifically, we develop an inverse-consistent constraint to encourage that a pair of images are symmetrically deformed toward one another, until both warped images are matched.” [W2890374903](https://openalex.org/W2890374903)

“The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.” [W2890374903](https://openalex.org/W2890374903)

## Research directions

Compare develop an inverse-consistent constraint with no supervision information, measuring encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints. [W2890374903](https://openalex.org/W2890374903)

Compare use a conditional variational autoencoder network with no anatomical constraints, measuring constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function. [W2904555209](https://openalex.org/W2904555209)

## Open questions

- How does the coarse-to-fine strategy in SAM contribute to the encoding of both global and local anatomical information?
- What is the role of the dice coefficient in the template matching technique for improving object detection and recognition accuracy?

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

**8. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> SAM generates semantic embeddings for each image pixel that describes its anatomical location or body part.

**9. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> A coarse-to-fine strategy ensures both global and local anatomical information are encoded.
