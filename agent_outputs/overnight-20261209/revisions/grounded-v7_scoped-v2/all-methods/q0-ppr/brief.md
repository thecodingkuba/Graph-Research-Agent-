# Which methods align deformable anatomical images while preserving plausible spatial transformations?

## Findings

“Most deconvolution algorithms assume shift-invariance; however, in realistic systems, the PSF varies laterally and axially across the field of view due to aberrations or design.” [W4200160233](https://openalex.org/W4200160233)

“Our approach, termed MultiWienerNet, uses multiple differentiable Wiener filters paired with a convolutional neural network to incorporate spatial variance.” [W4200160233](https://openalex.org/W4200160233)

## Research directions

Compare MultiWienerNet with shift-invariant algorithms, measuring alignment of deformable anatomical images. [W4200160233](https://openalex.org/W4200160233)

Compare U-Net with Transformer-based encoders, measuring recovery of localized spatial information. [W3127751679](https://openalex.org/W3127751679)

## Open questions

- What are the specific types of aberrations or design issues that MultiWienerNet addresses?
- How does the combination of U-Net with Transformers improve medical image segmentation compared to using Transformers alone?

## Source excerpts

**1. [Deep learning for fast spatially varying deconvolution](https://openalex.org/W4200160233)**

> Most deconvolution algorithms assume shift-invariance; however, in realistic systems, the PSF varies laterally and axially across the field of view due to aberrations or design.

**2. [Deep learning for fast spatially varying deconvolution](https://openalex.org/W4200160233)**

> Our approach, termed MultiWienerNet, uses multiple differentiable Wiener filters paired with a convolutional neural network to incorporate spatial variance.

**3. [TransUNet: Transformers Make Strong Encoders for Medical Image Segmentation](https://openalex.org/W3127751679)**

> We argue that Transformers can serve as strong encoders for medical image segmentation tasks, with the combination of U-Net to enhance finer details by recovering localized spatial information.
