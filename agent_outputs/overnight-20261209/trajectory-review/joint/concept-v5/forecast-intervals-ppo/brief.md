# How can time series forecasters construct reliable prediction intervals for changing observations?

## Findings

The text from source W3174911860 suggests that networks of linear first-order dynamical systems modulated via nonlinear interlinked gates can be used to construct models representing dynamical systems with varying (i.e., liquid) time-constants coupled to their hidden state, with outputs being computed by numerical differential equation solvers. This implies that such models can potentially be used to construct reliable prediction intervals for changing observations. [W3174911860](https://openalex.org/W3174911860)

## Research directions

{"research_question": "How can networks of linear first-order dynamical systems modulated via nonlinear interlinked gates improve the reliability of prediction intervals for time series data with changing observations?"}? [W3174911860](https://openalex.org/W3174911860)

## Open questions

- The text from source W2785485239 mentions that fully probabilistic SSMs are often hard to train, even for smaller problems, which suggests that the proposed method from this source may not be directly applicable to constructing reliable prediction intervals for changing observations without further development or optimization.

## Source excerpts

**1. [Liquid Time-constant Networks](https://openalex.org/W3174911860)**

> Instead of declaring a learning system's dynamics by implicit nonlinearities, we construct networks of linear first-order dynamical systems modulated via nonlinear interlinked gates.

**2. [Liquid Time-constant Networks](https://openalex.org/W3174911860)**

> The resulting models represent dynamical systems with varying (i.e., liquid) time-constants coupled to their hidden state, with outputs being computed by numerical differential equation solvers.

**3. [Probabilistic Recurrent State-Space Models](https://openalex.org/W2785485239)**

> Fully probabilistic SSMs, however, are often found hard to train, even for smaller problems.

**4. [Probabilistic Recurrent State-Space Models](https://openalex.org/W2785485239)**

> To overcome this limitation, we propose a novel model formulation and a scalable training algorithm based on doubly stochastic variational inference and Gaussian processes.
