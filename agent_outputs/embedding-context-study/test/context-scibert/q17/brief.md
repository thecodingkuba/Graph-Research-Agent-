# Which assumptions distinguish likelihood and distance methods for phylogenetic tree reconstruction?

## Findings

“Current paradigms for phylogenetic tree reconstruction rely on performing costly likelihood optimizations.” [W3148521828](https://openalex.org/W3148521828)

“The MCC method assumes that the sampled, fully resolved topology with the highest clade credibility is an adequate summary of the most probable clades, with parameter estimates from compatible sampled trees used to obtain the marginal distributions of parameters such as clade ages and branch lengths.” [W2766904389](https://openalex.org/W2766904389)

## Research directions

Compare likelihood with distance, measuring accuracy of phylogenetic tree reconstruction. [W3148521828](https://openalex.org/W3148521828) [W2766904389](https://openalex.org/W2766904389)

## Open questions

- What are the specific assumptions that distinguish likelihood and distance methods for phylogenetic tree reconstruction?
- How do the new substitution models described in W1771294277 facilitate root inference without the need for an outgroup?

## Source excerpts

**1. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> Current paradigms for phylogenetic tree reconstruction rely on performing costly likelihood optimizations.

**2. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> Consequently, existing methods suffer from the known tradeoff between accuracy and running time.

**3. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> ASTRAL-III limits the bipartition constraint set (X) to grow at most linearly with n and k.

**4. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> Moreover, it handles polytomies more efficiently than ASTRAL-II, exploits similarities between gene trees better, and uses several techniques to avoid searching parts of the search space that are mathematically guaranteed not to include the optimal tree.

**5. [Using RAxML to Infer Phylogenies](https://openalex.org/W1782752371)**

> Inference of phylogenetic trees under the maximum likelihood (ML) criterion represents a routine task in biological data analysis.

**6. [Using RAxML to Infer Phylogenies](https://openalex.org/W1782752371)**

> We also discuss what measures can be taken and what further analyses can be conducted when relationships in the inferred tree exhibit "low" support.

**7. [The Efficacy of Consensus Tree Methods for Summarizing Phylogenetic Relationships from a Posterior Sample of Trees Estimated from Morphological Data](https://openalex.org/W2766904389)**

> The MCC method assumes that the sampled, fully resolved topology with the highest clade credibility is an adequate summary of the most probable clades, with parameter estimates from compatible sampled trees used to obtain the marginal distributions of parameters such as clade ages and branch lengths.

**8. [The Efficacy of Consensus Tree Methods for Summarizing Phylogenetic Relationships from a Posterior Sample of Trees Estimated from Morphological Data](https://openalex.org/W2766904389)**

> Conversely, majority-rule consensus (MRC) trees represent a lower proportion of incorrect nodes when summarizing the same posterior samples of trees.

**9. [New substitution models for rooting phylogenetic trees](https://openalex.org/W1771294277)**

> The root of a phylogenetic tree is fundamental to its biological interpretation, but standard substitution models do not provide any information on its position.

**10. [New substitution models for rooting phylogenetic trees](https://openalex.org/W1771294277)**

> Here, we describe two recently developed models that relax the usual assumptions of stationarity and reversibility, thereby facilitating root inference without the need for an outgroup.
