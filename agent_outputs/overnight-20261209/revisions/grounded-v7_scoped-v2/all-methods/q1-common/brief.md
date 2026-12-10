# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“We present VoxelMorph, a fast learning-based framework for deformable, pairwise medical image registration.” [W2891631795](https://openalex.org/W2891631795)

“In contrast to this approach, and building on recent learning-based methods, we formulate registration as a function that maps an input image pair to a deformation field that aligns these images.” [W2891631795](https://openalex.org/W2891631795)

“Besides using the conventional smoothness constraint, we also propose an anti-folding constraint to further avoid folding in the transformation.” [W2890374903](https://openalex.org/W2890374903)

“The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.” [W2890374903](https://openalex.org/W2890374903)

## Research directions

Compare Introducing a deformation field that aligns input image pairs with Conventional smoothness constraint, measuring Reduced anatomical regularity violations and improved image matching quality. [W2891631795](https://openalex.org/W2891631795)

Compare Proposing an anti-folding constraint with No anti-folding constraint, measuring Prevention of image folding and improved anatomical regularity. [W2890374903](https://openalex.org/W2890374903)

## Open questions

- How does the proposed anti-folding constraint affect the computational efficiency of the registration process?
- What is the impact of the proposed deformation field on the robustness of the registration method in noisy or low-quality images?

## Source excerpts

**1. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> We present VoxelMorph, a fast learning-based framework for deformable, pairwise medical image registration.

**2. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> In contrast to this approach, and building on recent learning-based methods, we formulate registration as a function that maps an input image pair to a deformation field that aligns these images.

**3. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> Besides using the conventional smoothness constraint, we also propose an anti-folding constraint to further avoid folding in the transformation.

**4. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.
