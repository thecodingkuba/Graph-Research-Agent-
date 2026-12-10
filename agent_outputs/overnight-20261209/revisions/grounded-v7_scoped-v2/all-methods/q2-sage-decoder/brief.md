# How do community detection methods identify modules in a network at different scales?

## Findings

“Naively applying existing embedding algorithms to each snapshot of dynamic graphs independently usually leads to unsatisfactory performance in terms of stability, flexibility and efficiency.” [W2806983170](https://openalex.org/W2806983170)

“The major advantages of DynGEM include: (1) the embedding is stable over time, (2) it can handle growing dynamic graphs, and (3) it has better running time than using static embedding methods on each snapshot of a dynamic graph.” [W2806983170](https://openalex.org/W2806983170)

## Research directions

Compare DynGEM with naively applying existing embedding algorithms, measuring performance in terms of stability, flexibility and efficiency. [W3120216116](https://openalex.org/W3120216116)

Compare DHPE with static embedding methods on each snapshot of a dynamic graph, measuring better running time. [W3120216116](https://openalex.org/W3120216116)

## Open questions

- What are the specific high-order proximities preserved by DHPE?
- How does DynGEM ensure the stability of the embedding over time?

## Source excerpts

**1. [A Survey on Embedding Dynamic Graphs](https://openalex.org/W3120216116)**

> Afterward, we describe existing techniques and propose a taxonomy for dynamic graph embedding techniques based on algorithmic approaches, from matrix and tensor factorization to deep learning, random walks, and temporal point processes.

**2. [A Survey on Embedding Dynamic Graphs](https://openalex.org/W3120216116)**

> We also elucidate main applications, including dynamic link prediction, anomaly detection, and diffusion prediction, and we further state some promising research directions in the area.

**3. [DynGEM: Deep Embedding Method for Dynamic Graphs](https://openalex.org/W2806983170)**

> Naively applying existing embedding algorithms to each snapshot of dynamic graphs independently usually leads to unsatisfactory performance in terms of stability, flexibility and efficiency.

**4. [DynGEM: Deep Embedding Method for Dynamic Graphs](https://openalex.org/W2806983170)**

> The major advantages of DynGEM include: (1) the embedding is stable over time, (2) it can handle growing dynamic graphs, and (3) it has better running time than using static embedding methods on each snapshot of a dynamic graph.

**5. [High-order Proximity Preserved Embedding For Dynamic Networks](https://openalex.org/W2795735740)**

> In this paper, we propose a novel method of Dynamic High-order Proximity preserved Embedding (DHPE).

**6. [High-order Proximity Preserved Embedding For Dynamic Networks](https://openalex.org/W2795735740)**

> Specifically, we adopt the generalized SVD (GSVD) to preserve the high-order proximity.
