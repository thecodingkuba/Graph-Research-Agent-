# How does inverse rendering address ambiguity between surface reflectance and lighting?

## Findings

“Given the raw facial texture map extracted from the input image, our neural networks synthesize complete reflectance and displacement maps, as well as complete missing regions caused by occlusions.” [W2810993953](https://openalex.org/W2810993953)

“Often, the forward process from parameter- to measurement-space is a well-defined function, whereas the inverse problem is ambiguous: one measurement may map to multiple different sets of parameters.” [W2887540873](https://openalex.org/W2887540873)

“We implement a set of representative techniques to measure objects with different characteristics of reflectance and discuss the advantages and constraints of the techniques according to the comparative results.” [W2892786419](https://openalex.org/W2892786419)

## Research directions

Compare Inverse rendering with Ambiguous forward process, measuring Clear identification of surface reflectance and lighting parameters. [W2887540873](https://openalex.org/W2887540873) [W2892786419](https://openalex.org/W2892786419)

## Open questions

- How does the robust Retinex model improve the performance of enhancing low-light images?
- What is the role of the noise map in the robust Retinex model?

## Source excerpts

**1. [High-fidelity facial reflectance and geometry inference from an unconstrained image](https://openalex.org/W2810993953)**

> Given the raw facial texture map extracted from the input image, our neural networks synthesize complete reflectance and displacement maps, as well as complete missing regions caused by occlusions.

**2. [High-fidelity facial reflectance and geometry inference from an unconstrained image](https://openalex.org/W2810993953)**

> We demonstrate the effectiveness of our network design with robust texture completion from images of faces that are largely occluded.

**3. [Analyzing Inverse Problems with Invertible Neural Networks](https://openalex.org/W2887540873)**

> Often, the forward process from parameter- to measurement-space is a well-defined function, whereas the inverse problem is ambiguous: one measurement may map to multiple different sets of parameters.

**4. [High dynamic range 3D measurements with fringe projection profilometry: a review](https://openalex.org/W2892786419)**

> a scenario containing both dark and bright objects.

**5. [High dynamic range 3D measurements with fringe projection profilometry: a review](https://openalex.org/W2892786419)**

> We implement a set of representative techniques to measure objects with different characteristics of reflectance and discuss the advantages and constraints of the techniques according to the comparative results.

**6. [Deep Retinex Decomposition for Low-Light Enhancement](https://openalex.org/W2887817889)**

> In this paper, we collect a LOw-Light dataset (LOL) containing low/normal-light image pairs and propose a deep Retinex-Net learned on this dataset, including a Decom-Net for decomposition and an Enhance-Net for illumination adjustment.

**7. [Deep Retinex Decomposition for Low-Light Enhancement](https://openalex.org/W2887817889)**

> The network is learned with only key constraints including the consistent reflectance shared by paired low/normal-light images, and the smoothness of illumination.

**8. [Low-Light Enhancement Method Based on a Retinex Model for Structure Preservation](https://openalex.org/W4366493140)**

> To address the above problems, in this paper, we introduce a coefficient of variation (COV) with excellent performance in maintaining structural information, and then we propose a low-light image enhancement method that utilizes the COV to extract structural information from images.

**9. [Single Image Dehazing Using Saturation Line Prior](https://openalex.org/W4378804917)**

> In this paper, we observe that the pixels, which share the same surface reflectance coefficient in the local patches of haze-free images, exhibit a linear relationship between their saturation component and the reciprocal of their brightness component in the corresponding hazy images normalized by atmospheric light.

**10. [Single Image Dehazing Using Saturation Line Prior](https://openalex.org/W4378804917)**

> Furthermore, the intercept of the line described by this linear relationship on the saturation axis is exactly the saturation value of these pixels in the haze-free images.

**11. [Structure-Revealing Low-Light Image Enhancement Via Robust Retinex Model](https://openalex.org/W2791710889)**

> In this paper, we propose the robust Retinex model, which additionally considers a noise map compared with the conventional Retinex model, to improve the performance of enhancing low-light images accompanied by intensive noise.

**12. [Structure-Revealing Low-Light Image Enhancement Via Robust Retinex Model](https://openalex.org/W2791710889)**

> Specifically, we use norm to constrain the piece-wise smoothness of the illumination, adopt a fidelity term for gradients of the reflectance to reveal the structure details in low-light images, and make the first attempt to estimate a noise map out of the robust Retinex model.
