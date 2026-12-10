# Which methods align deformable anatomical images while preserving plausible spatial transformations?

## Findings

“Our network is a pure convolutional pyramid, which fully utilizes the advantages of the pyramid structure itself, but does not rely on any high-weight attentions or transformers.” [W4391582541](https://openalex.org/W4391582541)

“In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.” [W4391582541](https://openalex.org/W4391582541)

“In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.” [W2904555209](https://openalex.org/W2904555209)

“Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.” [W4381597786](https://openalex.org/W4381597786)

“In this paper, we propose a novel end-to-end dual-stream unsupervised framework, named TransMatch, where each image is fed into a separate stream branch, and each branch performs feature extraction independently.” [W4381597786](https://openalex.org/W4381597786)

## Research directions

Compare Recursive Deformable Pyramid Network with Inverse-Consistent Deep Networks, measuring alignment of deformable anatomical images while preserving plausible spatial transformations. [W4391582541](https://openalex.org/W4391582541) [W2890374903](https://openalex.org/W2890374903)

Compare TransMatch with Dual-Stream Feature Matching Network, measuring alignment of deformable anatomical images while preserving plausible spatial transformations. [W4381597786](https://openalex.org/W4381597786)

## Open questions

- What are the specific steps involved in the Recursive Deformable Pyramid Network for aligning deformable anatomical images?
- How does TransMatch's dual-stream approach improve the alignment of deformable anatomical images compared to the feature matching method?

## Source excerpts

**1. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> Our network is a pure convolutional pyramid, which fully utilizes the advantages of the pyramid structure itself, but does not rely on any high-weight attentions or transformers.

**2. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.

**3. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**4. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> This work describes a method to infer voxel-level transformation from higher-level correspondence information contained in anatomical labels.

**5. [Unsupervised 3D End-to-End Medical Image Registration With Volume Tweening Network](https://openalex.org/W2983976417)**

> We propose three innovative technical components: (1) An end-to-end cascading scheme that resolves large displacement; (2) An efficient integration of affine registration network; and (3) An additional invertibility loss that encourages backward consistency.

**6. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> We propose to learn a low-dimensional probabilistic deformation model from data which can be used for the registration and the analysis of deformations.

**7. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.

**8. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.

**9. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> In this paper, we propose a novel end-to-end dual-stream unsupervised framework, named TransMatch, where each image is fed into a separate stream branch, and each branch performs feature extraction independently.

**10. [Pulmonary CT Registration Through Supervised Learning With Convolutional Neural Networks](https://openalex.org/W2898403737)**

> This way, complex transformations with large displacements can be modeled without folding or tearing images.

**11. [Deep learning in medical image registration](https://openalex.org/W3113028252)**

> Image registration is a fundamental task in multiple medical image analysis applications.

**12. [Deep learning in medical image registration](https://openalex.org/W3113028252)**

> To this end, the main contributions of this paper are: (a) discussion of all deep learning-based medical image registration papers published since 2013 with significant methodological and/or functional contributions to the field; (b) analysis of the development and evolution of deep learning-based image registration methods, summarising the current trends and challenges in the domain; and (c) overview of unmet clinical needs and potential directions for future research in deep learning-based medical image registration.

**13. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> Nevertheless, ViT emphasizes the low-resolution features because of the consecutive downsamplings, result in a lack of detailed localization information, making it unsuitable for image registration.

**14. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> Inspired by them, we present ViT-V-Net, which bridges ViT and ConvNet to provide volumetric medical image registration.

**15. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> Learn2Reg covers a wide range of anatomies (brain, abdomen, and thorax), modalities (ultrasound, CT, MR), availability of annotations, as well as intra- and inter-patient registration evaluation.

**16. [Bidirectional Mapping Generative Adversarial Networks for Brain MR to PET Synthesis](https://openalex.org/W3194713134)**

> The most appealing part is that the proposed method can synthesize perceptually realistic PET images while preserving the diverse brain structures of different subjects.

**17. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> Regularization can help to avoid both physically implausible displacement fields and local minima during optimization.

**18. [Isotropic Total Variation Regularization of Displacements in Parametric Image Registration](https://openalex.org/W2520815785)**

> A key strength of our proposed method is that it does not depend on organ masks that are conventionally required by many algorithms to avoid errors at sliding interfaces.

**19. [Deep convolutional neural network and 3D deformable approach for tissue segmentation in musculoskeletal magnetic resonance imaging](https://openalex.org/W2737373222)**

> The 3D simplex deformable modeling refined the output from SegNet to preserve the overall shape and maintain a desirable smooth surface for musculoskeletal structure.

**20. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> RESULTS: The results suggest that DEEDS yielded the best registration performance.

**21. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> However, due to the overall low DSC values, and substantial portion of low-performing outliers, great care must be taken when image registration is used for local interpretation of abdominal CT.
