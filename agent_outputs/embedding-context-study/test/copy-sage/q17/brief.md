# Which assumptions distinguish likelihood and distance methods for phylogenetic tree reconstruction?

## Findings

“ASTRAL-III limits the bipartition constraint set (X) to grow at most linearly with n and k.” [W2801361050](https://openalex.org/W2801361050)

“Moreover, it handles polytomies more efficiently than ASTRAL-II, exploits similarities between gene trees better, and uses several techniques to avoid searching parts of the search space that are mathematically guaranteed not to include the optimal tree.” [W2801361050](https://openalex.org/W2801361050)

## Research directions

Compare ASTRAL-III with ASTRAL-II, measuring accuracy of species tree reconstruction. [W2801361050](https://openalex.org/W2801361050)

Compare new substitution models with standard substitution models, measuring root position. [W1771294277](https://openalex.org/W1771294277)

## Open questions

- What are the specific conditions under which ASTRAL-III outperforms ASTRAL-II in species tree reconstruction?
- How do the new substitution models for rooting phylogenetic trees compare to outgroups in terms of accuracy and efficiency?

## Source excerpts

**1. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> ASTRAL-III limits the bipartition constraint set (X) to grow at most linearly with n and k.

**2. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> Moreover, it handles polytomies more efficiently than ASTRAL-II, exploits similarities between gene trees better, and uses several techniques to avoid searching parts of the search space that are mathematically guaranteed not to include the optimal tree.

**3. [Minimum variance rooting of phylogenetic trees and implications for species tree reconstruction](https://openalex.org/W2743986353)**

> This issue has been long recognized; however, whether the potential for discordance between the species tree and gene trees impacts methods of rooting a phylogenetic tree has not been extensively studied.

**4. [Minimum variance rooting of phylogenetic trees and implications for species tree reconstruction](https://openalex.org/W2743986353)**

> In extensive simulations that consider discordance between gene trees and the species tree, we show that the new method is more accurate than midpoint rerooting, but its relative accuracy compared to using outgroups to root gene trees depends on the size of the dataset and levels of deviations from the strict clock.

**5. [New substitution models for rooting phylogenetic trees](https://openalex.org/W1771294277)**

> The root of a phylogenetic tree is fundamental to its biological interpretation, but standard substitution models do not provide any information on its position.

**6. [New substitution models for rooting phylogenetic trees](https://openalex.org/W1771294277)**

> We compare the performance of these models on a classic test case for phylogenetic methods, before considering two highly topical questions in evolutionary biology: the deep structure of the tree of life and the root of the archaeal radiation.

**7. [The Efficacy of Consensus Tree Methods for Summarizing Phylogenetic Relationships from a Posterior Sample of Trees Estimated from Morphological Data](https://openalex.org/W2766904389)**

> The MCC method assumes that the sampled, fully resolved topology with the highest clade credibility is an adequate summary of the most probable clades, with parameter estimates from compatible sampled trees used to obtain the marginal distributions of parameters such as clade ages and branch lengths.

**8. [The Efficacy of Consensus Tree Methods for Summarizing Phylogenetic Relationships from a Posterior Sample of Trees Estimated from Morphological Data](https://openalex.org/W2766904389)**

> Conversely, majority-rule consensus (MRC) trees represent a lower proportion of incorrect nodes when summarizing the same posterior samples of trees.

**9. [Using RAxML to Infer Phylogenies](https://openalex.org/W1782752371)**

> Inference of phylogenetic trees under the maximum likelihood (ML) criterion represents a routine task in biological data analysis.

**10. [Using RAxML to Infer Phylogenies](https://openalex.org/W1782752371)**

> We also discuss what measures can be taken and what further analyses can be conducted when relationships in the inferred tree exhibit "low" support.
