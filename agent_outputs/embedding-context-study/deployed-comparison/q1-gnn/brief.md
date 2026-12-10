# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“Specifically, we develop an inverse-consistent constraint to encourage that a pair of images are symmetrically deformed toward one another, until both warped images are matched.” [W2890374903](https://openalex.org/W2890374903)

“The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.” [W2890374903](https://openalex.org/W2890374903)

“Quality of landmark identification was assessed with intra- and inter-rater variability.” [W2605130824](https://openalex.org/W2605130824)

“RESULTS: The results suggest that DEEDS yielded the best registration performance.” [W2413073178](https://openalex.org/W2413073178)

“In abdominal CT images, the spine is registered with an average error of 4.82 mm.” [W2724890070](https://openalex.org/W2724890070)

## Research directions

Compare Inverse-consistent deep networks with DEEDS, measuring best registration performance. [W2890374903](https://openalex.org/W2890374903) [W2605130824](https://openalex.org/W2605130824) [W2413073178](https://openalex.org/W2413073178)

Compare Transformer-based dual-stream feature matching network with state-of-the-art methods, measuring state-of-the-art performance. [W2724890070](https://openalex.org/W2724890070) [W2620296437](https://openalex.org/W2620296437)

## Open questions

- How does incorporating anatomical constraints improve the accuracy of deformable registration?
- What is the impact of using differentiable exponentiation layers on the symmetry and diffeomorphic properties of transformations?

## Source excerpts

**1. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> Specifically, we develop an inverse-consistent constraint to encourage that a pair of images are symmetrically deformed toward one another, until both warped images are matched.

**2. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**3. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> Being able to reliably locate the same anatomical structure across varying images is a fundamental task in medical image analysis.

**4. [SAM: Self-Supervised Learning of Pixel-Wise Anatomical Embeddings in Radiological Images](https://openalex.org/W4224237482)**

> To produce such embeddings, we propose a pixel-level contrastive learning framework.

**5. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> However, a key contribution of this work is that we consider the face anatomy and introduce subspace skin thickness constraints into our model, which constrain the face to only valid expressions and helps counteract depth ambiguities in monocular tracking.

**6. [An anatomically-constrained local deformation model for monocular face capture](https://openalex.org/W2474891805)**

> Furthermore, by incorporating anatomical constraints we can automatically estimate the rigid motion of the skull, obtaining a rigid stabilization of the performance for free.

**7. [REtroSpective Evaluation of Cerebral Tumors (RESECT): A clinical database of pre-operative MRI and intra-operative ultrasound in low-grade glioma surgeries](https://openalex.org/W2605130824)**

> Retrospectively, corresponding anatomical landmarks were identified across US images of different surgical stages, and between MRI and US, and can be used to validate image registration algorithms.

**8. [REtroSpective Evaluation of Cerebral Tumors (RESECT): A clinical database of pre-operative MRI and intra-operative ultrasound in low-grade glioma surgeries](https://openalex.org/W2605130824)**

> Quality of landmark identification was assessed with intra- and inter-rater variability.

**9. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> However, due to the overall low DSC values, and substantial portion of low-performing outliers, great care must be taken when image registration is used for local interpretation of abdominal CT.

**10. [Evaluation of Six Registration Methods for the Human Abdomen on Clinically Acquired CT](https://openalex.org/W2413073178)**

> RESULTS: The results suggest that DEEDS yielded the best registration performance.

**11. [IC‐P‐174: Fast Automatic Segmentation of Hippocampal Subfields and Medial Temporal Lobe Subregions In 3 Tesla and 7 Tesla T2‐Weighted MRI](https://openalex.org/W2538104690)**

> ASHS uses deformable registration (Avants et al., 2008) to warp 20-30 expert-labeled example scans called atlases to a new subject’s T2w MRI scan, and combines the deformed segmentations using intelligent label fusion.

**12. [IC‐P‐174: Fast Automatic Segmentation of Hippocampal Subfields and Medial Temporal Lobe Subregions In 3 Tesla and 7 Tesla T2‐Weighted MRI](https://openalex.org/W2538104690)**

> We optimized the registration in ASHS using separable one-dimensional algorithms for computing the normalized cross-correlation metric of image similarity, as well as approximate deformation field regularization.

**13. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.

**14. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Comprehensive experiments are conducted on three 3D brain MR datasets, LPBA40, IXI, and OASIS, and the results show that the proposed method achieves state-of-the-art performance in several evaluation metrics compared to the commonly utilized registration methods, including SyN, NiftyReg, VoxelMorph, CycleMorph, ViT-V-Net, and TransMorph, demonstrating the effectiveness of our model in deformable medical image registration.

**15. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> In head MR images, the brain is registered to a labeled atlas with an average Dice coefficient of 92%, outperforming registration from mutual information as well as an existing 3D SIFT implementation.

**16. [Volumetric Image Registration From Invariant Keypoints](https://openalex.org/W2724890070)**

> In abdominal CT images, the spine is registered with an average error of 4.82 mm.

**17. [Template Matching Advances and Applications in Image Analysis](https://openalex.org/W2952145062)**

> Combining a template matching technique such as normalized cross-correlation or dice coefficient with a robust decision-making algorithm yields a significant improvement in the accuracy rate for object detection and recognition.

**18. [Template Matching Advances and Applications in Image Analysis](https://openalex.org/W2952145062)**

> In general, although template matching methods have restrictions which limit their application, they are recommended for use with other object recognition methods as pre- or post-processing steps.

**19. [Anatomically Constrained Neural Networks (ACNNs): Application to Cardiac Image Enhancement and Segmentation](https://openalex.org/W2620296437)**

> Incorporation of prior knowledge about organ shape and location is key to improve performance of image analysis approaches.

**20. [Anatomically Constrained Neural Networks (ACNNs): Application to Cardiac Image Enhancement and Segmentation](https://openalex.org/W2620296437)**

> The highly constrained nature of anatomical objects can be well captured with learning-based techniques.

**21. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> In particular, we use a conditional variational autoencoder network and constrain transformations to be symmetric and diffeomorphic by applying a differentiable exponentiation layer with a symmetric loss function.
