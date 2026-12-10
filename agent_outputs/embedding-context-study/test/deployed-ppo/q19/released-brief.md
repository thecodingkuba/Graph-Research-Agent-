# How does inverse rendering address ambiguity between surface reflectance and lighting?

## Open questions

- The collected sources did not establish a direct answer.

## Source excerpts

**1. [Analyzing Inverse Problems with Invertible Neural Networks](https://openalex.org/W2887540873)**

> Often, the forward process from parameter- to measurement-space is a well-defined function, whereas the inverse problem is ambiguous: one measurement may map to multiple different sets of parameters.

**2. [High dynamic range 3D measurements with fringe projection profilometry: a review](https://openalex.org/W2892786419)**

> We implement a set of representative techniques to measure objects with different characteristics of reflectance and discuss the advantages and constraints of the techniques according to the comparative results.

**3. [High-fidelity facial reflectance and geometry inference from an unconstrained image](https://openalex.org/W2810993953)**

> Given the raw facial texture map extracted from the input image, our neural networks synthesize complete reflectance and displacement maps, as well as complete missing regions caused by occlusions.

**4. [High-fidelity facial reflectance and geometry inference from an unconstrained image](https://openalex.org/W2810993953)**

> We present a deep learning-based technique to infer high-quality facial reflectance and geometry given a single unconstrained image of the subject, which may contain partial occlusions and arbitrary illumination conditions.

**5. [A review on dark channel prior based image dehazing algorithms](https://openalex.org/W2287129901)**

> The removal of haze, called dehazing, is typically performed under the physical degradation model, which necessitates a solution of an ill-posed inverse problem.

**6. [A review on dark channel prior based image dehazing algorithms](https://openalex.org/W2287129901)**

> Our detailed survey and experimental analysis on DCP-based methods will help readers understand the effectiveness of the individual step of the dehazing process and will facilitate development of advanced dehazing algorithms.

**7. [Adaptive digital fringe projection technique for high dynamic range three-dimensional shape measurement](https://openalex.org/W2321191494)**

> It is a challenge for any optical method to measure objects with a large range of reflectivity variation across the surface.

**8. [Adaptive digital fringe projection technique for high dynamic range three-dimensional shape measurement](https://openalex.org/W2321191494)**

> Compared to previous high dynamic range 3-D scan methods using many exposures and fringe pattern projections, which consumes a lot of time, the proposed technique uses only two preliminary steps of fringe pattern projection and image capture to generate the adapted fringe patterns, by adaptively adjusting the pixel-wise intensity of the projected fringe patterns based on the saturated pixels in the captured images of the surface being measured.

**9. [A Light Transport Framework for Lenslet Light Field Cameras](https://openalex.org/W2012451647)**

> Moreover, it is very difficult to evaluate the design of a light field camera because a new design is usually reported with its prototype and rendering algorithm, both of which affect resolution.

**10. [Local light field fusion: practical view synthesis with prescriptive sampling guidelines](https://openalex.org/W2964288609)**

> Instead, we propose an algorithm for view synthesis from an irregular grid of sampled views that first expands each sampled view into a local light field via a multiplane image (MPI) scene representation, then renders novel views by blending adjacent local light fields.

**11. [Local light field fusion: practical view synthesis with prescriptive sampling guidelines](https://openalex.org/W2964288609)**

> We extend traditional plenoptic sampling theory to derive a bound that specifies precisely how densely users should sample views of a given scene when using our algorithm.
