# How do community detection methods identify modules in a network at different scales?

## Findings

“Unlike most approaches that represent nodes as point vectors in a low-dimensional continuous space, we embed each node as a Gaussian distribution, allowing us to capture uncertainty about the representation.” [W2771035597](https://openalex.org/W2771035597)

“Learning latent representations of nodes in graphs is an important and ubiquitous task with widespread applications such as link prediction, node classification, and graph visualization.” [W4394669517](https://openalex.org/W4394669517)

“In this paper, we present subgraph2vec, a novel approach for learning latent representations of rooted subgraphs from large graphs inspired by recent advancements in Deep Learning and Graph Kernels.” [W2468480579](https://openalex.org/W2468480579)

## Research directions

Compare subgraph2vec with state-of-the-art graph kernels, measuring improvements in classification and clustering accuracies. [W2468480579](https://openalex.org/W2468480579)

Compare graph2vec with substructure representation learning approaches, measuring significant improvements. [W2737925311](https://openalex.org/W2737925311)

## Open questions

- What are the intrinsic graph properties that are preserved in graph embedding techniques?
- How does the mutual information between patch representations and high-level summaries of graphs contribute to the success of DGI?

## Source excerpts

**1. [Deep Gaussian Embedding of Graphs: Unsupervised Inductive Learning via Ranking](https://openalex.org/W2771035597)**

> Unlike most approaches that represent nodes as point vectors in a low-dimensional continuous space, we embed each node as a Gaussian distribution, allowing us to capture uncertainty about the representation.

**2. [Deep Gaussian Embedding of Graphs: Unsupervised Inductive Learning via Ranking](https://openalex.org/W2771035597)**

> Furthermore, we propose an unsupervised method that handles inductive learning scenarios and is applicable to different types of graphs: plain/attributed, directed/undirected.

**3. [Machine Learning on Graphs: A Model and Comprehensive Taxonomy](https://openalex.org/W3022208364)**

> Graph representation learning methods have generally fallen into three main categories, based on the availability of labeled data.

**4. [Machine Learning on Graphs: A Model and Comprehensive Taxonomy](https://openalex.org/W3022208364)**

> GraphSage, Graph Convolutional Networks, Graph Attention Networks), and unsupervised learning of graph representations (e.g.

**5. [Graph representation learning: a survey](https://openalex.org/W2971865858)**

> Various graph embedding techniques have been developed to convert the raw graph data into a low-dimensional vector representation while preserving the intrinsic graph properties.

**6. [Deep Graph Infomax](https://openalex.org/W2893944917)**

> DGI relies on maximizing mutual information between patch representations and corresponding high-level summaries of graphs---both derived using established graph convolutional network architectures.

**7. [Deep Graph Infomax](https://openalex.org/W2893944917)**

> In contrast to most prior approaches to unsupervised learning with GCNs, DGI does not rely on random walk objectives, and is readily applicable to both transductive and inductive learning setups.

**8. [graph2vec: Learning Distributed Representations of Graphs](https://openalex.org/W2737925311)**

> graph2vec's embeddings are learnt in an unsupervised manner and are task agnostic.

**9. [graph2vec: Learning Distributed Representations of Graphs](https://openalex.org/W2737925311)**

> Our experiments on several benchmark and large real-world datasets show that graph2vec achieves significant improvements in classification and clustering accuracies over substructure representation learning approaches and are competitive with state-of-the-art graph kernels.

**10. [Dynamic Graph Representation Learning via Self-Attention Networks](https://openalex.org/W4394669517)**

> Learning latent representations of nodes in graphs is an important and ubiquitous task with widespread applications such as link prediction, node classification, and graph visualization.

**11. [subgraph2vec: Learning Distributed Representations of Rooted Sub-graphs from Large Graphs](https://openalex.org/W2468480579)**

> In this paper, we present subgraph2vec, a novel approach for learning latent representations of rooted subgraphs from large graphs inspired by recent advancements in Deep Learning and Graph Kernels.

**12. [subgraph2vec: Learning Distributed Representations of Rooted Sub-graphs from Large Graphs](https://openalex.org/W2468480579)**

> subgraph2vec leverages on local information obtained from neighbourhoods of nodes to learn their latent representations in an unsupervised fashion.
