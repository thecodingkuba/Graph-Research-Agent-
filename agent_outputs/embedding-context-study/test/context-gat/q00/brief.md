# Which methods align deformable anatomical images while preserving plausible spatial transformations?

## Findings

“Our network is a pure convolutional pyramid, which fully utilizes the advantages of the pyramid structure itself, but does not rely on any high-weight attentions or transformers.” [W4391582541](https://openalex.org/W4391582541)

“In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.” [W4391582541](https://openalex.org/W4391582541)

“We propose to learn a low-dimensional probabilistic deformation model from data which can be used for the registration and the analysis of deformations.” [W2904555209](https://openalex.org/W2904555209)

“In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.” [W2904555209](https://openalex.org/W2904555209)

## Research directions

Compare Recursive Deformable Pyramid Network with Transformer-Based Dual-Stream Feature Matching Network, measuring Improved alignment of deformable anatomical images while preserving plausible spatial transformations. [W2890374903](https://openalex.org/W2890374903) [W4381597786](https://openalex.org/W4381597786) [W2983976417](https://openalex.org/W2983976417)

Compare Conditional Variational Autoencoder Network with Convolutional Neural Network, measuring Enhanced registration accuracy and preservation of diffeomorphic property. [W2904555209](https://openalex.org/W2904555209)

## Open questions

- What are the limitations of the Recursive Deformable Pyramid Network in terms of handling large displacement?
- How does the Transformer-Based Dual-Stream Feature Matching Network compare in terms of feature matching efficiency and accuracy?

## Source excerpts

**1. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> Our network is a pure convolutional pyramid, which fully utilizes the advantages of the pyramid structure itself, but does not rely on any high-weight attentions or transformers.

**2. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.

**3. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**4. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.

**5. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> In this paper, we propose a novel end-to-end dual-stream unsupervised framework, named TransMatch, where each image is fed into a separate stream branch, and each branch performs feature extraction independently.

**6. [Unsupervised 3D End-to-End Medical Image Registration With Volume Tweening Network](https://openalex.org/W2983976417)**

> We propose three innovative technical components: (1) An end-to-end cascading scheme that resolves large displacement; (2) An efficient integration of affine registration network; and (3) An additional invertibility loss that encourages backward consistency.

**7. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> We propose to learn a low-dimensional probabilistic deformation model from data which can be used for the registration and the analysis of deformations.

**8. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.

**9. [Pulmonary CT Registration Through Supervised Learning With Convolutional Neural Networks](https://openalex.org/W2898403737)**

> We present a deformable registration method based on a 3-D convolutional neural network, together with a framework for training such a network.

**10. [Pulmonary CT Registration Through Supervised Learning With Convolutional Neural Networks](https://openalex.org/W2898403737)**

> The network is trained on synthetic random transformations which are applied to a small set of representative images for the desired application.

**11. [Deep learning in medical image registration](https://openalex.org/W3113028252)**

> The last couple of years have seen a dramatic increase in the development of deep learning-based medical image registration algorithms.

**12. [Deep learning in medical image registration](https://openalex.org/W3113028252)**

> This review is aimed at understanding the clinical applications and challenges that drove this innovation, analysing the functionality and limitations of existing approaches, and at providing insights to open challenges and as yet unmet clinical needs that could shape future research directions.

**13. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> The Learn2Reg challenge addresses these limitations by providing a multi-task medical image registration data set for comprehensive characterisation of deformable registration algorithms.

**14. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> We established an easily accessible framework for training and validation of 3D registration methods, which enabled the compilation of results of over 65 individual method submissions from more than 20 unique teams.

**15. [Template Matching Advances and Applications in Image Analysis](https://openalex.org/W2952145062)**

> Additionally, deformable models and templates originating from classic template matching were discussed.

**16. [Template Matching Advances and Applications in Image Analysis](https://openalex.org/W2952145062)**

> These models have broad applications in image registration, and they are a fundamental aspect of novel machine vision or deep learning algorithms, such as convolutional neural networks (CNN), which perform shift and scale invariant functions followed by classification.

**17. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> However, the performances of ConvNets are still limited by lacking the understanding of long-range spatial relations in an image.

**18. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> Nevertheless, ViT emphasizes the low-resolution features because of the consecutive downsamplings, result in a lack of detailed localization information, making it unsuitable for image registration.

**19. [Image Registration With Fourier-Based Image Correlation: A Comprehensive Review of Developments and Applications](https://openalex.org/W2973247625)**

> Fourier-based image correlation is a powerful area-based image registration technique, which involves aligning images based on a translation model or similarity model by means of the image information and operation in the frequency domain.

**20. [Image Registration With Fourier-Based Image Correlation: A Comprehensive Review of Developments and Applications](https://openalex.org/W2973247625)**

> Specifically, this review introduces the principal laws underlying these methods, presents a survey of the existing subpixel methods calculated both in the spatial domain and in the frequency domain, summarizes the major applications from three aspects, and discusses the challenges and possible directions of future research.

**21. [Deep convolutional neural network and 3D deformable approach for tissue segmentation in musculoskeletal magnetic resonance imaging](https://openalex.org/W2737373222)**

> The 3D simplex deformable modeling refined the output from SegNet to preserve the overall shape and maintain a desirable smooth surface for musculoskeletal structure.
