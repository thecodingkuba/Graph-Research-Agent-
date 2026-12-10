# Which methods align deformable anatomical images while preserving plausible spatial transformations?

## Findings

“The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.” [W2890374903](https://openalex.org/W2890374903)

“To this end, we propose a novel recursive deformable pyramid (RDP) network for unsupervised non-rigid registration.” [W4391582541](https://openalex.org/W4391582541)

“In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.” [W4391582541](https://openalex.org/W4391582541)

“The 3D simplex deformable modeling refined the output from SegNet to preserve the overall shape and maintain a desirable smooth surface for musculoskeletal structure.” [W2737373222](https://openalex.org/W2737373222)

“We propose three innovative technical components: (1) An end-to-end cascading scheme that resolves large displacement; (2) An efficient integration of affine registration network; and (3) An additional invertibility loss that encourages backward consistency.” [W2983976417](https://openalex.org/W2983976417)

## Research directions

Compare Recursive Deformable Pyramid Network with 3D simplex deformable modeling, measuring Preservation of overall shape and maintenance of a desirable smooth surface for musculoskeletal structure. [W3156621598](https://openalex.org/W3156621598)

Compare VoxelMorph with Feature matching, measuring Establishing the correspondence of regions between two images. [W2891631795](https://openalex.org/W2891631795) [W4381597786](https://openalex.org/W4381597786)

## Open questions

- What is the impact of the step-by-step recursion strategy in the Recursive Deformable Pyramid Network on the accuracy of deformable image registration?
- How does the end-to-end cascading scheme in the Unsupervised 3D End-to-End Medical Image Registration network improve the registration of large displacement images?

## Source excerpts

**1. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**2. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> We present VoxelMorph, a fast learning-based framework for deformable, pairwise medical image registration.

**3. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> We parameterize the function via a convolutional neural network (CNN), and optimize the parameters of the neural network on a set of images.

**4. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.

**5. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Then, we implement explicit multilevel feature matching between image pairs via the query-key matching idea of the self-attention mechanism in the Transformer model.

**6. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> To this end, we propose a novel recursive deformable pyramid (RDP) network for unsupervised non-rigid registration.

**7. [Recursive Deformable Pyramid Network for Unsupervised Medical Image Registration](https://openalex.org/W4391582541)**

> In particular, our network leverages a step-by-step recursion strategy with the integration of high-level semantics to predict the deformation field from coarse to fine, while ensuring the rationality of the deformation field.

**8. [Deep convolutional neural network and 3D deformable approach for tissue segmentation in musculoskeletal magnetic resonance imaging](https://openalex.org/W2737373222)**

> The 3D simplex deformable modeling refined the output from SegNet to preserve the overall shape and maintain a desirable smooth surface for musculoskeletal structure.

**9. [Unsupervised 3D End-to-End Medical Image Registration With Volume Tweening Network](https://openalex.org/W2983976417)**

> We propose three innovative technical components: (1) An end-to-end cascading scheme that resolves large displacement; (2) An efficient integration of affine registration network; and (3) An additional invertibility loss that encourages backward consistency.

**10. [Pulmonary CT Registration Through Supervised Learning With Convolutional Neural Networks](https://openalex.org/W2898403737)**

> We present a deformable registration method based on a 3-D convolutional neural network, together with a framework for training such a network.

**11. [Pulmonary CT Registration Through Supervised Learning With Convolutional Neural Networks](https://openalex.org/W2898403737)**

> The network is trained on synthetic random transformations which are applied to a small set of representative images for the desired application.

**12. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> The recently proposed Vision Transformer (ViT) for image classification uses a purely self-attention-based model that learns long-range spatial relations to focus on the relevant parts of an image.

**13. [ViT-V-Net: Vision Transformer for Unsupervised Volumetric Medical Image Registration](https://openalex.org/W3156621598)**

> Nevertheless, ViT emphasizes the low-resolution features because of the consecutive downsamplings, result in a lack of detailed localization information, making it unsuitable for image registration.

**14. [Template Matching Advances and Applications in Image Analysis](https://openalex.org/W2952145062)**

> Combining a template matching technique such as normalized cross-correlation or dice coefficient with a robust decision-making algorithm yields a significant improvement in the accuracy rate for object detection and recognition.

**15. [Template Matching Advances and Applications in Image Analysis](https://openalex.org/W2952145062)**

> Additionally, deformable models and templates originating from classic template matching were discussed.

**16. [Automatic prostate and prostate zones segmentation of magnetic resonance images using DenseNet-like U-net](https://openalex.org/W3081623163)**

> Our initial results show Dense-2 U-net to be more accurate than state-of-the-art U-net for automatic segmentation of the prostate and prostate zones.

**17. [Automatic prostate and prostate zones segmentation of magnetic resonance images using DenseNet-like U-net](https://openalex.org/W3081623163)**

> [Formula: see text]%.
