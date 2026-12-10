# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“To this end, we propose an Inverse-Consistent deep Network (ICNet) for unsupervised deformable image registration.” [W2890374903](https://openalex.org/W2890374903)

“The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.” [W2890374903](https://openalex.org/W2890374903)

## Research directions

Compare SAM with ICNet, measuring evaluation of anatomical embeddings and registration performance. [W4224237482](https://openalex.org/W4224237482)

Compare ICNet with Tikhonov regularization, measuring registration accuracy near interfaces. [W2520815785](https://openalex.org/W2520815785)

## Open questions

- How does the coarse-to-fine strategy in SAM contribute to the encoding of global and local anatomical information?
- What specific characteristics of non-smooth displacement fields in the thorax and abdomen during respiration are enabled by the isotropic Total Variation regularization in ICNet?

## Source excerpts

**1. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> To this end, we propose an Inverse-Consistent deep Network (ICNet) for unsupervised deformable image registration.

**2. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**3. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> SAM generates semantic embeddings for each image pixel that describes its anatomical location or body part.

**4. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> A coarse-to-fine strategy ensures both global and local anatomical information are encoded.

**5. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> Tikhonov regularization (squared l2 -norm) is unable to correctly represent non-smooth displacement fields, that can, for example, occur at sliding interfaces in the thorax and abdomen in image time-series during respiration.

**6. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> In this paper, isotropic Total Variation (TV) regularization is used to enable accurate registration near such interfaces.
