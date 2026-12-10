# Which methods align deformable anatomical images while preserving plausible spatial transformations?

## Findings

“Plug-and-play (PnP) priors constitute one of the most widely used frameworks for solving computational imaging problems through the integration of physical models and learned models.” [W4313526215](https://openalex.org/W4313526215)

“Such methods are traditionally formulated as optimization problems that are solved iteratively by simultaneously enforcing data consistency and incorporating prior models.” [W2765431787](https://openalex.org/W2765431787)

“Our approach resolves these issues by leveraging the nature of primal-dual splitting, yielding a very flexible plug-and-play image restoration method.” [W2620976957](https://openalex.org/W2620976957)

## Research directions

Compare Plug-and-Play Priors with ADMM-based formulation, measuring improvement in convergence and flexibility of plug-and-play image restoration methods. [W2765431787](https://openalex.org/W2765431787) [W2618880398](https://openalex.org/W2618880398)

Compare Primal-dual splitting with nonlocal means denoising algorithm, measuring resolution of issues in image restoration. [W2620976957](https://openalex.org/W2620976957)

## Open questions

- What are the sufficient mathematical conditions for the convergence of the plug-and-play approach?
- How does the Score-Matching by Denoising (SMD) framework clarify the interpretation of Regularization by Denoising (RED) algorithms?

## Source excerpts

**1. [Plug-and-Play Methods for Integrating Physical and Learned Models in Computational Imaging: Theory, algorithms, and applications](https://openalex.org/W4313526215)**

> Plug-and-play (PnP) priors constitute one of the most widely used frameworks for solving computational imaging problems through the integration of physical models and learned models.

**2. [A Plug-and-Play Priors Approach for Solving Nonlinear Imaging Inverse Problems](https://openalex.org/W2765431787)**

> Such methods are traditionally formulated as optimization problems that are solved iteratively by simultaneously enforcing data consistency and incorporating prior models.

**3. [A Plug-and-Play Priors Approach for Solving Nonlinear Imaging Inverse Problems](https://openalex.org/W2765431787)**

> The key advantage of the proposed formulation over the original ADMM-based one is that it does not need to perform an inversion on the forward model.

**4. [Primal-Dual Plug-and-Play Image Restoration](https://openalex.org/W2620976957)**

> We propose a new plug-and-play image restoration method based on primal-dual splitting.

**5. [Primal-Dual Plug-and-Play Image Restoration](https://openalex.org/W2620976957)**

> Our approach resolves these issues by leveraging the nature of primal-dual splitting, yielding a very flexible plug-and-play image restoration method.

**6. [Plug-and-Play Priors for Bright Field Electron Tomography and Sparse Interpolation](https://openalex.org/W2296055064)**

> We also present sufficient mathematical conditions that ensure convergence of the plug-and-play approach, and we use these insights to design a new nonlocal means denoising algorithm.

**7. [Plug-and-Play Unplugged: Optimization-Free Reconstruction Using Consensus Equilibrium](https://openalex.org/W2618880398)**

> Such methods motivated the recently developed Plug-and-Play prior method, which provides a framework to use advanced denoising algorithms as regularizers in inversion.

**8. [Plug-and-Play Unplugged: Optimization-Free Reconstruction Using Consensus Equilibrium](https://openalex.org/W2618880398)**

> Regularized inversion methods for image reconstruction are used widely due to their tractability and their ability to combine complex physical sensor models with useful regularity criteria.

**9. [Regularization by Denoising: Clarifications and New Interpretations](https://openalex.org/W2805167149)**

> To explain the RED algorithms, we propose a new framework called Score-Matching by Denoising (SMD), which aims to match a "score" (i.e., the gradient of a log-prior).

**10. [Regularization by Denoising: Clarifications and New Interpretations](https://openalex.org/W2805167149)**

> Furthermore, we interpret the RED algorithms from Romano et al.
