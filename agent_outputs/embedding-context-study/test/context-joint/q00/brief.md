# Which methods align deformable anatomical images while preserving plausible spatial transformations?

## Findings

“The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.” [W2890374903](https://openalex.org/W2890374903)

“We propose three innovative technical components: (1) An end-to-end cascading scheme that resolves large displacement; (2) An efficient integration of affine registration network; and (3) An additional invertibility loss that encourages backward consistency.” [W2983976417](https://openalex.org/W2983976417)

“In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.” [W2904555209](https://openalex.org/W2904555209)

## Research directions

Compare Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration with Recursive Deformable Pyramid Network, measuring Improved registration accuracy without supervision and with inverse-consistent constraints. [W4391582541](https://openalex.org/W4391582541)

Compare Learning a Probabilistic Model for Diffeomorphic Registration with ViT-V-Net, measuring Enhanced registration performance with diffeomorphic constraints and probabilistic modeling. [W2904555209](https://openalex.org/W2904555209) [W3156621598](https://openalex.org/W3156621598)

## Open questions

- What are the specific advantages of the inverse-consistent constraints over other registration methods?
- How does the probabilistic model in Learning a Probabilistic Model for Diffeomorphic Registration contribute to the registration process?

## Source excerpts

**1. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**2. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> To this end, we propose a novel recursive deformable pyramid (RDP) network for unsupervised non-rigid registration.

**3. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.

**4. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.

**5. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Then, we implement explicit multilevel feature matching between image pairs via the query-key matching idea of the self-attention mechanism in the Transformer model.

**6. [Unsupervised 3D End-to-End Medical Image Registration With Volume Tweening Network](https://openalex.org/W2983976417)**

> We propose three innovative technical components: (1) An end-to-end cascading scheme that resolves large displacement; (2) An efficient integration of affine registration network; and (3) An additional invertibility loss that encourages backward consistency.

**7. [Template Matching Advances and Applications in Image Analysis](https://openalex.org/W2952145062)**

> Combining a template matching technique such as normalized cross-correlation or dice coefficient with a robust decision-making algorithm yields a significant improvement in the accuracy rate for object detection and recognition.

**8. [Template Matching Advances and Applications in Image Analysis](https://openalex.org/W2952145062)**

> Additionally, deformable models and templates originating from classic template matching were discussed.

**9. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.

**10. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> However, only a few studies have comprehensively compared medical image registration approaches on a wide range of clinically relevant tasks.

**11. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> The Learn2Reg challenge addresses these limitations by providing a multi-task medical image registration data set for comprehensive characterisation of deformable registration algorithms.

**12. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> Nevertheless, ViT emphasizes the low-resolution features because of the consecutive downsamplings, result in a lack of detailed localization information, making it unsuitable for image registration.

**13. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> Inspired by them, we present ViT-V-Net, which bridges ViT and ConvNet to provide volumetric medical image registration.

**14. [Deep learning in medical image registration](https://openalex.org/W3113028252)**

> To this end, the main contributions of this paper are: (a) discussion of all deep learning-based medical image registration papers published since 2013 with significant methodological and/or functional contributions to the field; (b) analysis of the development and evolution of deep learning-based image registration methods, summarising the current trends and challenges in the domain; and (c) overview of unmet clinical needs and potential directions for future research in deep learning-based medical image registration.

**15. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> We present a method for image registration based on 3D scale- and rotation-invariant keypoints.

**16. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> Rotation invariance is proven mathematically.
