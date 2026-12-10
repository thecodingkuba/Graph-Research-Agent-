# How do deformable registration objectives balance image matching and anatomical regularity?

## Findings

“We present VoxelMorph, a fast learning-based framework for deformable, pairwise medical image registration.” [W2891631795](https://openalex.org/W2891631795)

“In contrast to this approach, and building on recent learning-based methods, we formulate registration as a function that maps an input image pair to a deformation field that aligns these images.” [W2891631795](https://openalex.org/W2891631795)

“Comprehensive experiments are conducted on three 3D brain MR datasets, LPBA40, IXI, and OASIS, and the results show that the proposed method achieves state-of-the-art performance in several evaluation metrics compared to the commonly utilized registration methods, including SyN, NiftyReg, VoxelMorph, CycleMorph, ViT-V-Net, and TransMorph, demonstrating the effectiveness of our model in deformable medical image registration.” [W4381597786](https://openalex.org/W4381597786)

## Research directions

Compare Learn2Reg challenge with VoxelMorph, CycleMorph, ViT-V-Net, TransMorph, measuring state-of-the-art performance in several evaluation metrics. [W4200630926](https://openalex.org/W4200630926)

Compare Inverse-Consistent deep Network (ICNet) with no supervision information, measuring encourages the diffeomoprhic property of the transformation. [W2890374903](https://openalex.org/W2890374903)

## Open questions

- How does the Learn2Reg challenge address the limitations of previous registration methods?
- What is the role of the inverse-consistent and anti-folding constraints in encouraging the diffeomoprhic property of the transformation?

## Source excerpts

**1. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> We present VoxelMorph, a fast learning-based framework for deformable, pairwise medical image registration.

**2. [VoxelMorph: A Learning Framework for Deformable Medical Image Registration](https://openalex.org/W2891631795)**

> In contrast to this approach, and building on recent learning-based methods, we formulate registration as a function that maps an input image pair to a deformation field that aligns these images.

**3. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> To this end, we propose an Inverse-Consistent deep Network (ICNet) for unsupervised deformable image registration.

**4. [Inverse-Consistent Deep Networks for Unsupervised Deformable Image Registration](https://openalex.org/W2890374903)**

> The proposed method does not require any supervision information, while encouraging the diffeomoprhic property of the transformation via the proposed inverse-consistent and anti-folding constraints.

**5. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> This limits the development of registration methods, the adoption of research advances into practice, and a fair benchmark across competing approaches.

**6. [Learn2Reg: Comprehensive Multi-Task Medical Image Registration Challenge, Dataset and Evaluation in the Era of Deep Learning](https://openalex.org/W4200630926)**

> The Learn2Reg challenge addresses these limitations by providing a multi-task medical image registration data set for comprehensive characterisation of deformable registration algorithms.

**7. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Feature matching, which refers to establishing the correspondence of regions between two images (usually voxel features), is a crucial prerequisite of feature-based registration.

**8. [TransMatch: A Transformer-Based Multilevel Dual-Stream Feature Matching Network for Unsupervised Deformable Image Registration](https://openalex.org/W4381597786)**

> Comprehensive experiments are conducted on three 3D brain MR datasets, LPBA40, IXI, and OASIS, and the results show that the proposed method achieves state-of-the-art performance in several evaluation metrics compared to the commonly utilized registration methods, including SyN, NiftyReg, VoxelMorph, CycleMorph, ViT-V-Net, and TransMorph, demonstrating the effectiveness of our model in deformable medical image registration.

**9. [Optimization and comparative evaluation of nonlinear deformation algorithms for atlas-based segmentation of DBS target nuclei](https://openalex.org/W2893439962)**

> In contrast, for clinical applications such as functional neurosurgery and deep brain stimulation (DBS), proper alignment of subcortical structures between template and individual space is important.

**10. [Optimization and comparative evaluation of nonlinear deformation algorithms for atlas-based segmentation of DBS target nuclei](https://openalex.org/W2893439962)**

> Nonlinear registration of individual brain MRI scans to standard brain templates is common practice in neuroimaging and multiple registration algorithms have been developed and refined over the last 20 years.

**11. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> It enables to compare deformations, to generate normal or pathological deformations for any new image, or to transport deformations from one image pair to any other image.

**12. [Learning a Probabilistic Model for Diffeomorphic Registration](https://openalex.org/W2904555209)**

> We also present a formulation that includes spatial regularization such as the diffusion-based filters.
