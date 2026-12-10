# Which methods align deformable anatomical images while preserving plausible spatial transformations?

## Findings

“Our network is a pure convolutional pyramid, which fully utilizes the advantages of the pyramid structure itself, but does not rely on any high-weight attentions or transformers.” [W4391582541](https://openalex.org/W4391582541)

“In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.” [W4391582541](https://openalex.org/W4391582541)

“Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.” [W4381597786](https://openalex.org/W4381597786)

“In this paper, we propose a novel end-to-end dual-stream unsupervised framework, named TransMatch, where each image is fed into a separate stream branch, and each branch performs feature extraction independently.” [W4381597786](https://openalex.org/W4381597786)

“In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.” [W2904555209](https://openalex.org/W2904555209)

## Research directions

Compare TransMatch with Supervised Learning, measuring Improved accuracy in unsupervised deformable image registration with feature matching and dual-stream architecture. [W4381597786](https://openalex.org/W4381597786)

Compare Recursive Deformable Pyramid Network with Convolutional Neural Networks, measuring Enhanced performance in unsupervised medical image registration with recursive pyramid structure. [W4391582541](https://openalex.org/W4391582541)

## Open questions

- What are the specific advantages of the Recursive Deformable Pyramid Network over Convolutional Neural Networks in medical image registration?
- How does the TransMatch framework improve upon the dual-stream architecture for unsupervised deformable image registration?

## Source excerpts

**1. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> Our network is a pure convolutional pyramid, which fully utilizes the advantages of the pyramid structure itself, but does not rely on any high-weight attentions or transformers.

**2. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.

**3. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> The recently proposed Vision Transformer (ViT) for image classification uses a purely self-attention-based model that learns long-range spatial relations to focus on the relevant parts of an image.

**4. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> Nevertheless, ViT emphasizes the low-resolution features because of the consecutive downsamplings, result in a lack of detailed localization information, making it unsuitable for image registration.

**5. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**6. [Weakly-supervised convolutional neural networks for multimodal image registration](https://openalex.org/W2816936748)**

> This work describes a method to infer voxel-level transformation from higher-level correspondence information contained in anatomical labels.

**7. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.

**8. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> In this paper, we propose a novel end-to-end dual-stream unsupervised framework, named TransMatch, where each image is fed into a separate stream branch, and each branch performs feature extraction independently.

**9. [Unsupervised 3D End-to-End Medical Image Registration With Volume Tweening Network](https://openalex.org/W2983976417)**

> We propose three innovative technical components: (1) An end-to-end cascading scheme that resolves large displacement; (2) An efficient integration of affine registration network; and (3) An additional invertibility loss that encourages backward consistency.

**10. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> Rotation invariance is proven mathematically.

**11. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> This paper is freely available as a cross-platform software library.

**12. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> We propose to learn a low-dimensional probabilistic deformation model from data which can be used for the registration and the analysis of deformations.

**13. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.

**14. [Pulmonary CT Registration Through Supervised Learning With Convolutional Neural Networks](https://openalex.org/W2898403737)**

> This way, complex transformations with large displacements can be modeled without folding or tearing images.

**15. [Pulmonary CT Registration Through Supervised Learning With Convolutional Neural Networks](https://openalex.org/W2898403737)**

> We show that a small training set can be used to train the network, while still allowing generalization to a separate pulmonary CT data set containing data from a different patient group, acquired using a different scanner and scan protocol.

**16. [Bidirectional Mapping Generative Adversarial Networks for Brain MR to PET Synthesis](https://openalex.org/W3194713134)**

> Image contexts and latent vectors are effectively used for brain MR-to-PET synthesis.

**17. [Bidirectional Mapping Generative Adversarial Networks for Brain MR to PET Synthesis](https://openalex.org/W3194713134)**

> Specifically, a bidirectional mapping mechanism is designed to embed the semantic information of PET images into the high-dimensional latent space.

**18. [Deep learning and alignment of spatially resolved single-cell transcriptomes with Tangram](https://openalex.org/W3208940117)**

> To overcome these limitations we present Tangram, a method that aligns sc/snRNA-seq data to various forms of spatial data collected from the same region, including MERFISH, STARmap, smFISH, Spatial Transcriptomics (Visium) and histological images.

**19. [Deep learning and alignment of spatially resolved single-cell transcriptomes with Tangram](https://openalex.org/W3208940117)**

> Tangram can map any type of sc/snRNA-seq data, including multimodal data such as those from SHARE-seq, which we used to reveal spatial patterns of chromatin accessibility.

**20. [Accurate Cervical Cell Segmentation from Overlapping Clumps in Pap Smear Images](https://openalex.org/W2512138407)**

> An evaluation carried out using two different datasets demonstrates the superiority of our proposed method over the state-of-the-art methods in terms of segmentation accuracy.

**21. [OS-SIFT: A Robust SIFT-Like Algorithm for High-Resolution Optical-to-SAR Image Registration in Suburban Areas](https://openalex.org/W2792119716)**

> Considering the inherent properties of SAR images and optical images, the multiscale ratio of exponentially weighted averages and multiscale Sobel operators are used to calculate consistent gradients for the SAR images and optical images on the basis of which, as a result, two Harris scale spaces can be constructed.

**22. [OS-SIFT: A Robust SIFT-Like Algorithm for High-Resolution Optical-to-SAR Image Registration in Suburban Areas](https://openalex.org/W2792119716)**

> Keypoints are detected by finding the local maxima in the scale space followed by a localization refinement method based on the spatial relationship of the keypoints.
