# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.” [W2474891805](https://openalex.org/W2474891805)

“Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.” [W2474891805](https://openalex.org/W2474891805)

“Specifically, we develop an inverse-consistent constraint to encourage that a pair of images are symmetrically deformed toward one another, until both warped images are matched.” [W2890374903](https://openalex.org/W2890374903)

“The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.” [W2890374903](https://openalex.org/W2890374903)

## Research directions

Compare develop an inverse-consistent constraint with no supervision information, measuring encouraging the diffeomoprhic property of the transformation. [W2890374903](https://openalex.org/W2890374903)

Compare use a coarse-to-fine strategy with no specific strategy, measuring encoding both global and local anatomical information. [W4224237482](https://openalex.org/W4224237482)

## Open questions

- How does the coarse-to-fine strategy in ASHS contribute to the encoding of anatomical information?
- What is the role of the inverse-consistent constraint in ensuring the diffeomorphism of the transformation?

## Source excerpts

**1. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.

**2. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.

**3. [IC‐P‐174: Fast Automatic Segmentation of Hippocampal Subfields and Medial Temporal Lobe Subregions In 3 Tesla and 7 Tesla T2‐Weighted MRI](https://openalex.org/W2538104690)**

> ASHS uses deformable registration (Avants et al., 2008) to warp 20-30 expert-labeled example scans called atlases to a new subject’s T2w MRI scan, and combines the deformed segmentations using intelligent label fusion.

**4. [IC‐P‐174: Fast Automatic Segmentation of Hippocampal Subfields and Medial Temporal Lobe Subregions In 3 Tesla and 7 Tesla T2‐Weighted MRI](https://openalex.org/W2538104690)**

> We optimized the registration in ASHS using separable one-dimensional algorithms for computing the normalized cross-correlation metric of image similarity, as well as approximate deformation field regularization.

**5. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> SAM generates semantic embeddings for each image pixel that describes its anatomical location or body part.

**6. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> A coarse-to-fine strategy ensures both global and local anatomical information are encoded.

**7. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> Specifically, we develop an inverse-consistent constraint to encourage that a pair of images are symmetrically deformed toward one another, until both warped images are matched.

**8. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**9. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> RESULTS: The results suggest that DEEDS yielded the best registration performance.

**10. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> However, due to the overall low DSC values, and substantial portion of low-performing outliers, great care must be taken when image registration is used for local interpretation of abdominal CT.
