# Which assumptions distinguish likelihood and distance methods for phylogenetic tree reconstruction?

## Findings

“ASTRAL-III limits the bipartition constraint set (X) to grow at most linearly with n and k.” [W2801361050](https://openalex.org/W2801361050)

“Moreover, it handles polytomies more efficiently than ASTRAL-II, exploits similarities between gene trees better, and uses several techniques to avoid searching parts of the search space that are mathematically guaranteed not to include the optimal tree.” [W2801361050](https://openalex.org/W2801361050)

“Here, we describe two recently developed models that relax the usual assumptions of stationarity and reversibility, thereby facilitating root inference without the need for an outgroup.” [W1771294277](https://openalex.org/W1771294277)

## Research directions

Compare likelihood optimization with distance methods, measuring accuracy of phylogenetic tree reconstruction. [W3148521828](https://openalex.org/W3148521828)

Compare outgroup rooting with rooting without outgroups, measuring root position accuracy. [W2743986353](https://openalex.org/W2743986353)

## Open questions

- What are the specific assumptions that distinguish likelihood and distance methods for phylogenetic tree reconstruction?
- How do the new substitution models described in W1771294277 relax the assumptions of stationarity and reversibility?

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

> Here, we describe two recently developed models that relax the usual assumptions of stationarity and reversibility, thereby facilitating root inference without the need for an outgroup.

**7. [Using RAxML to Infer Phylogenies](https://openalex.org/W1782752371)**

> We also discuss what measures can be taken and what further analyses can be conducted when relationships in the inferred tree exhibit "low" support.

**8. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> Current paradigms for phylogenetic tree reconstruction rely on performing costly likelihood optimizations.

**9. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> Consequently, existing methods suffer from the known tradeoff between accuracy and running time.
