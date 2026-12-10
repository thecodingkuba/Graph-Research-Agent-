# Which methods align deformable anatomical images while preserving plausible spatial transformations?

## Findings

“The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.” [W2890374903](https://openalex.org/W2890374903)

“We propose three innovative technical components: (1) An end-to-end cascading scheme that resolves large displacement; (2) An efficient integration of affine registration network; and (3) An additional invertibility loss that encourages backward consistency.” [W2983976417](https://openalex.org/W2983976417)

“Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.” [W4381597786](https://openalex.org/W4381597786)

## Research directions

Compare VoxelMorph with Recursive Deformable Pyramid Network, measuring Improved accuracy in unsupervised medical image registration. [W2891631795](https://openalex.org/W2891631795) [W4391582541](https://openalex.org/W4391582541)

Compare Transformer-based dual-stream feature matching with Self-attention mechanism, measuring Enhanced feature matching for deformable image registration. [W4381597786](https://openalex.org/W4381597786)

## Open questions

- What is the impact of the differentiable exponentiation layer on the accuracy of diffeomorphic transformations?
- How does the use of semantic embeddings in radiological images affect the performance of deformable image registration?

## Source excerpts

**1. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**2. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> We present VoxelMorph, a fast learning-based framework for deformable, pairwise medical image registration.

**3. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> We parameterize the function via a convolutional neural network (CNN), and optimize the parameters of the neural network on a set of images.

**4. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> To this end, we propose a novel recursive deformable pyramid (RDP) network for unsupervised non-rigid registration.

**5. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.

**6. [Unsupervised 3D End-to-End Medical Image Registration With Volume Tweening Network](https://openalex.org/W2983976417)**

> We propose three innovative technical components: (1) An end-to-end cascading scheme that resolves large displacement; (2) An efficient integration of affine registration network; and (3) An additional invertibility loss that encourages backward consistency.

**7. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.

**8. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Then, we implement explicit multilevel feature matching between image pairs via the query-key matching idea of the self-attention mechanism in the Transformer model.

**9. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.

**10. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> The recently proposed Vision Transformer (ViT) for image classification uses a purely self-attention-based model that learns long-range spatial relations to focus on the relevant parts of an image.

**11. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> Nevertheless, ViT emphasizes the low-resolution features because of the consecutive downsamplings, result in a lack of detailed localization information, making it unsuitable for image registration.

**12. [Deep learning in medical image registration](https://openalex.org/W3113028252)**

> To this end, the main contributions of this paper are: (a) discussion of all deep learning-based medical image registration papers published since 2013 with significant methodological and/or functional contributions to the field; (b) analysis of the development and evolution of deep learning-based image registration methods, summarising the current trends and challenges in the domain; and (c) overview of unmet clinical needs and potential directions for future research in deep learning-based medical image registration.

**13. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> However, only a few studies have comprehensively compared medical image registration approaches on a wide range of clinically relevant tasks.

**14. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> The Learn2Reg challenge addresses these limitations by providing a multi-task medical image registration data set for comprehensive characterisation of deformable registration algorithms.

**15. [Pulmonary CT Registration Through Supervised Learning With Convolutional Neural Networks](https://openalex.org/W2898403737)**

> We present a deformable registration method based on a 3-D convolutional neural network, together with a framework for training such a network.

**16. [Pulmonary CT Registration Through Supervised Learning With Convolutional Neural Networks](https://openalex.org/W2898403737)**

> The network is trained on synthetic random transformations which are applied to a small set of representative images for the desired application.

**17. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> SAM generates semantic embeddings for each image pixel that describes its anatomical location or body part.

**18. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> To produce such embeddings, we propose a pixel-level contrastive learning framework.

**19. [Bidirectional Mapping Generative Adversarial Networks for Brain MR to PET Synthesis](https://openalex.org/W3194713134)**

> Image contexts and latent vectors are effectively used for brain MR-to-PET synthesis.

**20. [Bidirectional Mapping Generative Adversarial Networks for Brain MR to PET Synthesis](https://openalex.org/W3194713134)**

> Specifically, a bidirectional mapping mechanism is designed to embed the semantic information of PET images into the high-dimensional latent space.
