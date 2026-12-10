# How can a predictive model distinguish uncertainty due to noisy observations from uncertainty about its parameters?

## Findings

“The method is computationally efficient, has little memory requirements and is well suited for problems that are large in terms of data and/or parameters.” [W2964121744](https://openalex.org/W2964121744)

“The method is also appropriate for non-stationary objectives and problems with very noisy and/or sparse gradients.” [W2964121744](https://openalex.org/W2964121744)

## Research directions

Compare Adam optimization method with Stochastic gradient descent, measuring prediction accuracy improvement on noisy data. [W2964121744](https://openalex.org/W2964121744)

Compare Adam optimization method with Gradient descent with momentum, measuring reduced variance in parameter estimates. [W2964121744](https://openalex.org/W2964121744)

## Open questions

- How does the Adam method handle non-stationary objectives?
- What is the effect of Adam on the uncertainty of parameter estimates in sparse gradient scenarios?

## Source excerpts

**1. [Adam: A Method for Stochastic Optimization](https://openalex.org/W2964121744)**

> The method is computationally efficient, has little memory requirements and is well suited for problems that are large in terms of data and/or parameters.

**2. [Adam: A Method for Stochastic Optimization](https://openalex.org/W2964121744)**

> The method is also appropriate for non-stationary objectives and problems with very noisy and/or sparse gradients.
