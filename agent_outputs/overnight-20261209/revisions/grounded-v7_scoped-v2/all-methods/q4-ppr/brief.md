# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“Numerical Gaussian processes, by construction, are designed to deal with cases where (a) all we observe are noisy data on black-box initial conditions, and (b) we are interested in quantifying the uncertainty associated with such noisy data in our solutions to time-dependent partial differential equations.” [W2605147767](https://openalex.org/W2605147767)

“This is an attempt to construct structured and data-efficient learning machines, which are explicitly informed by the underlying physics that possibly generated the observed data.” [W2605147767](https://openalex.org/W2605147767)

## Research directions

Compare Numerical Gaussian Processes with black-box initial conditions, measuring quantifying uncertainty associated with noisy data. [W2605147767](https://openalex.org/W2605147767)

Compare KalmanNet with classic filtering methods, measuring overcoming non-linearities and model mismatch. [W3183282730](https://openalex.org/W3183282730)

## Open questions

- How does the choice of initial conditions affect the ability of Numerical Gaussian Processes to quantify uncertainty?
- What is the impact of model mismatch on the performance of KalmanNet compared to classic filtering methods?

## Source excerpts

**1. [Adam: A Method for Stochastic Optimization](https://openalex.org/W2964121744)**

> The method is computationally efficient, has little memory requirements and is well suited for problems that are large in terms of data and/or parameters.

**2. [Adam: A Method for Stochastic Optimization](https://openalex.org/W2964121744)**

> The method is also appropriate for non-stationary objectives and problems with very noisy and/or sparse gradients.

**3. [Informed Machine Learning - A Taxonomy and Survey of Integrating Prior Knowledge into Learning Systems](https://openalex.org/W3006087551)**

> We provide a definition and propose a concept for informed machine learning which illustrates its building blocks and distinguishes it from conventional machine learning.

**4. [Numerical Gaussian Processes for Time-Dependent and Nonlinear Partial Differential Equations](https://openalex.org/W2605147767)**

> Numerical Gaussian processes, by construction, are designed to deal with cases where (a) all we observe are noisy data on black-box initial conditions, and (b) we are interested in quantifying the uncertainty associated with such noisy data in our solutions to time-dependent partial differential equations.

**5. [Numerical Gaussian Processes for Time-Dependent and Nonlinear Partial Differential Equations](https://openalex.org/W2605147767)**

> This is an attempt to construct structured and data-efficient learning machines, which are explicitly informed by the underlying physics that possibly generated the observed data.

**6. [KalmanNet: Neural Network Aided Kalman Filtering for Partially Known Dynamics](https://openalex.org/W3183282730)**

> We demonstrate numerically that KalmanNet overcomes non-linearities and model mismatch, outperforming classic filtering methods operating with both mismatched and accurate domain knowledge.
