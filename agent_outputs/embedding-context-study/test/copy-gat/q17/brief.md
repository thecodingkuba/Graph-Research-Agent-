# Which assumptions distinguish likelihood and distance methods for phylogenetic tree reconstruction?

## Findings

“Current paradigms for phylogenetic tree reconstruction rely on performing costly likelihood optimizations.” [W3148521828](https://openalex.org/W3148521828)

“In extensive simulations that consider discordance between gene trees and the species tree, we show that the new method is more accurate than midpoint rerooting, but its relative accuracy compared to using outgroups to root gene trees depends on the size of the dataset and levels of deviations from the strict clock.” [W2743986353](https://openalex.org/W2743986353)

## Research directions

Compare new substitution models for rooting phylogenetic trees with standard substitution models, measuring performance comparison on a classic test case for phylogenetic methods. [W3148521828](https://openalex.org/W3148521828) [W1771294277](https://openalex.org/W1771294277)

Compare minimum variance rooting of phylogenetic trees with midpoint rerooting, measuring relative accuracy compared to using outgroups to root gene trees. [W2743986353](https://openalex.org/W2743986353) [W2127567371](https://openalex.org/W2127567371)

## Open questions

- What is the impact of discordance between gene trees and the species tree on methods of rooting a phylogenetic tree?
- How do tree reconstruction artifacts in SSU rRNA phylogenies affect the robustness of phylogenetic tree spaces?

## Source excerpts

**1. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> Current paradigms for phylogenetic tree reconstruction rely on performing costly likelihood optimizations.

**2. [Harnessing machine learning to guide phylogenetic-tree search algorithms](https://openalex.org/W3148521828)**

> Consequently, existing methods suffer from the known tradeoff between accuracy and running time.

**3. [New substitution models for rooting phylogenetic trees](https://openalex.org/W1771294277)**

> The root of a phylogenetic tree is fundamental to its biological interpretation, but standard substitution models do not provide any information on its position.

**4. [New substitution models for rooting phylogenetic trees](https://openalex.org/W1771294277)**

> We compare the performance of these models on a classic test case for phylogenetic methods, before considering two highly topical questions in evolutionary biology: the deep structure of the tree of life and the root of the archaeal radiation.

**5. [Minimum variance rooting of phylogenetic trees and implications for species tree reconstruction](https://openalex.org/W2743986353)**

> This issue has been long recognized; however, whether the potential for discordance between the species tree and gene trees impacts methods of rooting a phylogenetic tree has not been extensively studied.

**6. [Minimum variance rooting of phylogenetic trees and implications for species tree reconstruction](https://openalex.org/W2743986353)**

> In extensive simulations that consider discordance between gene trees and the species tree, we show that the new method is more accurate than midpoint rerooting, but its relative accuracy compared to using outgroups to root gene trees depends on the size of the dataset and levels of deviations from the strict clock.

**7. [Extending the Conserved Phylogenetic Core of Archaea Disentangles the Evolution of the Third Domain of Life](https://openalex.org/W2127567371)**

> Moreover, SSU rRNA phylogenies can be heavily biased by tree reconstruction artifacts.

**8. [Robust Analysis of Phylogenetic Tree Space](https://openalex.org/W4200051093)**

> I find that phylogenetic similarities between cladograms are most accurately depicted in tree spaces derived from information-theoretic tree distances or the quartet distance.

**9. [Robust Analysis of Phylogenetic Tree Space](https://openalex.org/W4200051093)**

> Robinson-Foulds tree spaces exhibit prominent distortions and often fail to group trees according to phylogenetic similarity, whereas the strong influence of tree shape on the Kendall-Colijn distance makes its tree space unsuitable for many purposes.

**10. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> ASTRAL-III limits the bipartition constraint set (X) to grow at most linearly with n and k.

**11. [ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees](https://openalex.org/W2801361050)**

> Moreover, it handles polytomies more efficiently than ASTRAL-II, exploits similarities between gene trees better, and uses several techniques to avoid searching parts of the search space that are mathematically guaranteed not to include the optimal tree.
