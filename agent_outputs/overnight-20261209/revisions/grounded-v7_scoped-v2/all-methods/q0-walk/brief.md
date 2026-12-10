# Which methods align deformable anatomical images while preserving plausible spatial transformations?

## Findings

“This work describes a method to infer voxel-level transformation from higher-level correspondence information contained in anatomical labels.” [W2816936748](https://openalex.org/W2816936748)

“We present VoxelMorph, a fast learning-based framework for deformable, pairwise medical image registration.” [W2891631795](https://openalex.org/W2891631795)

“In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.” [W4391582541](https://openalex.org/W4391582541)

“Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.” [W4381597786](https://openalex.org/W4381597786)

“Comprehensive experiments are conducted on three 3D brain MR datasets, LPBA40, IXI, and OASIS, and the results show that the proposed method achieves state-of-the-art performance in several evaluation metrics compared to the commonly utilized registration methods, including SyN, NiftyReg, VoxelMorph, CycleMorph, ViT-V-Net, and TransMorph, demonstrating the effectiveness of our model in deformable medical image registration.” [W4381597786](https://openalex.org/W4381597786)

## Research directions

Compare VoxelMorph with SyN, NiftyReg, VoxelMorph, CycleMorph, ViT-V-Net, TransMorph, measuring state-of-the-art performance in several evaluation metrics. [W2891631795](https://openalex.org/W2891631795) [W4381597786](https://openalex.org/W4381597786)

Compare Recursive Deformable Pyramid Network with VoxelMorph, measuring state-of-the-art performance in several evaluation metrics. [W4391582541](https://openalex.org/W4391582541)

## Open questions

- What are the limitations of the proposed inverse-consistent and anti-folding constraints in encouraging the diffeomorphis property of the transformation?
- How does the use of a conditional variational autoencoder network in Learning a Probabilistic Model for Diffeomorphic Registration contribute to the regularization of displacement fields?

## Source excerpts

**1. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> This work describes a method to infer voxel-level transformation from higher-level correspondence information contained in anatomical labels.

**2. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> We present VoxelMorph, a fast learning-based framework for deformable, pairwise medical image registration.

**3. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> Our method promises to speed up medical image analysis and processing pipelines, while facilitating novel directions in learning-based registration and its applications.

**4. [Unsupervised 3D End-to-End Medical Image Registration With Volume Tweening Network](https://openalex.org/W2983976417)**

> We propose three innovative technical components: (1) An end-to-end cascading scheme that resolves large displacement; (2) An efficient integration of affine registration network; and (3) An additional invertibility loss that encourages backward consistency.

**5. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> Our network is a pure convolutional pyramid, which fully utilizes the advantages of the pyramid structure itself, but does not rely on any high-weight attentions or transformers.

**6. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.

**7. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**8. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.

**9. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Comprehensive experiments are conducted on three 3D brain MR datasets, LPBA40, IXI, and OASIS, and the results show that the proposed method achieves state-of-the-art performance in several evaluation metrics compared to the commonly utilized registration methods, including SyN, NiftyReg, VoxelMorph, CycleMorph, ViT-V-Net, and TransMorph, demonstrating the effectiveness of our model in deformable medical image registration.

**10. [Pulmonary CT Registration Through Supervised Learning With Convolutional Neural Networks](https://openalex.org/W2898403737)**

> This way, complex transformations with large displacements can be modeled without folding or tearing images.

**11. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> Regularization can help to avoid both physically implausible displacement fields and local minima during optimization.

**12. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> A key strength of our proposed method is that it does not depend on organ masks that are conventionally required by many algorithms to avoid errors at sliding interfaces.

**13. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.

**14. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> Rotation invariance is proven mathematically.

**15. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> This paper is freely available as a cross-platform software library.

**16. [Deep learning in medical image registration](https://openalex.org/W3113028252)**

> The last couple of years have seen a dramatic increase in the development of deep learning-based medical image registration algorithms.

**17. [Deep learning in medical image registration](https://openalex.org/W3113028252)**

> This review is aimed at understanding the clinical applications and challenges that drove this innovation, analysing the functionality and limitations of existing approaches, and at providing insights to open challenges and as yet unmet clinical needs that could shape future research directions.

**18. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> Learn2Reg covers a wide range of anatomies (brain, abdomen, and thorax), modalities (ultrasound, CT, MR), availability of annotations, as well as intra- and inter-patient registration evaluation.

**19. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> The recently proposed Vision Transformer (ViT) for image classification uses a purely self-attention-based model that learns long-range spatial relations to focus on the relevant parts of an image.

**20. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> Inspired by them, we present ViT-V-Net, which bridges ViT and ConvNet to provide volumetric medical image registration.
