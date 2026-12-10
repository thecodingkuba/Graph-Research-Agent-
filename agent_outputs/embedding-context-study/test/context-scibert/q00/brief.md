# Which methods align deformable anatomical images while preserving plausible spatial transformations?

## Findings

“Our network is a pure convolutional pyramid, which fully utilizes the advantages of the pyramid structure itself, but does not rely on any high-weight attentions or transformers.” [W4391582541](https://openalex.org/W4391582541)

“In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.” [W4391582541](https://openalex.org/W4391582541)

“Nevertheless, ViT emphasizes the low-resolution features because of the consecutive downsamplings, result in a lack of detailed localization information, making it unsuitable for image registration.” [W3156621598](https://openalex.org/W3156621598)

“The experimental results presented here demonstrate that the proposed architecture achieves superior performance to several top-performing registration methods.” [W3156621598](https://openalex.org/W3156621598)

“This work describes a method to infer voxel-level transformation from higher-level correspondence information contained in anatomical labels.” [W2816936748](https://openalex.org/W2816936748)

## Research directions

Compare Recursive Deformable Pyramid Network with Transformer-based dual-stream network, measuring Improved registration accuracy and performance compared to existing methods. [W4391582541](https://openalex.org/W4391582541) [W2983976417](https://openalex.org/W2983976417)

Compare Vision Transformer (ViT) with Convolutional Neural Network (SegNet), measuring Enhanced registration from invariant keypoints. [W3156621598](https://openalex.org/W3156621598) [W2816936748](https://openalex.org/W2816936748)

## Open questions

- What is the impact of the inverse-consistent and anti-folding constraints in the Inverse-Consistent Deep Networks method?
- How does the bidirectional mapping mechanism in the Bidirectional Mapping Generative Adversarial Networks method contribute to brain MR-to-PET synthesis?

## Source excerpts

**1. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> Our network is a pure convolutional pyramid, which fully utilizes the advantages of the pyramid structure itself, but does not rely on any high-weight attentions or transformers.

**2. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.

**3. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.

**4. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> In this paper, we propose a novel end-to-end dual-stream unsupervised framework, named TransMatch, where each image is fed into a separate stream branch, and each branch performs feature extraction independently.

**5. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**6. [Unsupervised 3D End-to-End Medical Image Registration With Volume Tweening Network](https://openalex.org/W2983976417)**

> We propose three innovative technical components: (1) An end-to-end cascading scheme that resolves large displacement; (2) An efficient integration of affine registration network; and (3) An additional invertibility loss that encourages backward consistency.

**7. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> Nevertheless, ViT emphasizes the low-resolution features because of the consecutive downsamplings, result in a lack of detailed localization information, making it unsuitable for image registration.

**8. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> The experimental results presented here demonstrate that the proposed architecture achieves superior performance to several top-performing registration methods.

**9. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> We propose to learn a low-dimensional probabilistic deformation model from data which can be used for the registration and the analysis of deformations.

**10. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.

**11. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> Rotation invariance is proven mathematically.

**12. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> This paper is freely available as a cross-platform software library.

**13. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> This work describes a method to infer voxel-level transformation from higher-level correspondence information contained in anatomical labels.

**14. [Deep convolutional neural network and 3D deformable approach for tissue segmentation in musculoskeletal magnetic resonance imaging](https://openalex.org/W2737373222)**

> The 3D simplex deformable modeling refined the output from SegNet to preserve the overall shape and maintain a desirable smooth surface for musculoskeletal structure.

**15. [Bidirectional Mapping Generative Adversarial Networks for Brain MR to PET Synthesis](https://openalex.org/W3194713134)**

> Image contexts and latent vectors are effectively used for brain MR-to-PET synthesis.

**16. [Bidirectional Mapping Generative Adversarial Networks for Brain MR to PET Synthesis](https://openalex.org/W3194713134)**

> Specifically, a bidirectional mapping mechanism is designed to embed the semantic information of PET images into the high-dimensional latent space.
