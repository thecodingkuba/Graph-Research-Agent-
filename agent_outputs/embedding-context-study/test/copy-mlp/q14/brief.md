# How can density-based clustering recover irregularly shaped groups in noisy data?

## Findings

“A new density-based clustering algorithm, RNN-DBSCAN, is presented which uses reverse nearest neighbor counts as an estimate of observation density.” [W2779640815](https://openalex.org/W2779640815)

“RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.” [W2779640815](https://openalex.org/W2779640815)

“We then summarize and compare the representative approaches on (1) emotion feature extraction, including both handcrafted and deep features, (2) learning methods on dominant emotion recognition, personalized emotion prediction, emotion distribution learning, and learning from noisy data or few labels, and (3) AICA based applications.” [W3174134652](https://openalex.org/W3174134652)

“Our technique, k-fingerprinting, performs better than current state-of-the-art attacks even against website fingerprinting defenses, and we show that it is possible to launch a website fingerprinting attack in the face of a large amount of noisy data.” [W2269460187](https://openalex.org/W2269460187)

“The proposed method, unlike our previous approach PhaseNet, does not require post-processing, highly robust to noise, accurately unwraps the phase even at the severe noise level of -5 dB, and can unwrap the phase maps even at relatively high dynamic ranges.” [W3010584812](https://openalex.org/W3010584812)

## Research directions

Compare RNN-DBSCAN with DBSCAN, measuring performance improvement in noisy data scenarios. [W2273827415](https://openalex.org/W2273827415) [W2904965361](https://openalex.org/W2904965361)

Compare k-fingerprinting with current state-of-the-art attacks, measuring performance improvement in noisy data scenarios. [W2269460187](https://openalex.org/W2269460187)

## Open questions

- What is the effect of noise level on the performance of RNN-DBSCAN?
- How does k-fingerprinting perform in scenarios with a large amount of noisy data?

## Source excerpts

**1. [Robust Multi-View Clustering With Noisy Correspondence](https://openalex.org/W4400524870)**

> This assumption is unrealistic in many real-world scenarios, where noise, occlusion, or sensor differences can inevitably cause misaligned data.

**2. [Learning Robust and Discriminative Subspace With Low-Rank Constraints](https://openalex.org/W2273827415)**

> Subspace learning is widely used in extracting discriminative features for classification.

**3. [Learning Robust and Discriminative Subspace With Low-Rank Constraints](https://openalex.org/W2273827415)**

> However, when data are contaminated with severe noise, the performance of most existing subspace learning methods would be limited.

**4. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> A new density-based clustering algorithm, RNN-DBSCAN, is presented which uses reverse nearest neighbor counts as an estimate of observation density.

**5. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**6. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> KNN-BLOCK DBSCAN uses a fast approximate kNN algorithm, namely, FLANN, to detect core-blocks (CBs), noncore-blocks, and noise-blocks within which all points have the same type, then a fast algorithm for merging CBs and assigning noncore points to proper clusters is also invented to speedup the clustering process.

**7. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.

**8. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> It has been introduced into supervised learning by Xia et al.

**9. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> Learning graphs from data automatically have shown encouraging performance on clustering and semisupervised learning tasks.

**10. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> The proposed model is able to boost the performance of data clustering, semisupervised classification, and data recovery significantly, primarily due to two key factors: 1) enhanced low-rank recovery by exploiting the graph smoothness assumption and 2) improved graph construction by exploiting clean data recovered by RPCA.

**11. [Principal Component 2-D Long Short-Term Memory for Font Recognition on Single Chinese Characters](https://openalex.org/W2028587221)**

> However, traditional CCFR systems do not handle noisy data effectively.

**12. [Robust Sparse Linear Discriminant Analysis](https://openalex.org/W2791052411)**

> Moreover, the proposed method is robust to the noisy data.

**13. [Fuzzy System Based Medical Image Processing for Brain Disease Prediction](https://openalex.org/W3192851400)**

> The imaging mechanism of NMR (Nuclear Magnetic Resonance) and the complexity of human brain tissues cause the brain MRI (Magnetic Resonance Imaging) images to present varying degrees of noise, weak boundaries, and artifacts.

**14. [Affective Image Content Analysis: Two Decades Review and New Perspectives](https://openalex.org/W3174134652)**

> We then summarize and compare the representative approaches on (1) emotion feature extraction, including both handcrafted and deep features, (2) learning methods on dominant emotion recognition, personalized emotion prediction, emotion distribution learning, and learning from noisy data or few labels, and (3) AICA based applications.

**15. [TabTransformer: Tabular Data Modeling Using Contextual Embeddings](https://openalex.org/W3111356309)**

> Furthermore, we demonstrate that the contextual embeddings learned from TabTransformer are highly robust against both missing and noisy data features, and provide better interpretability.

**16. [TabTransformer: Tabular Data Modeling Using Contextual Embeddings](https://openalex.org/W3111356309)**

> The Transformer layers transform the embeddings of categorical features into robust contextual embeddings to achieve higher prediction accuracy.

**17. [k-fingerprinting: a Robust Scalable Website Fingerprinting Technique](https://openalex.org/W2269460187)**

> We present a new website fingerprinting technique based on random decision forests and evaluate performance over standard web pages as well as Tor hidden services, on a larger scale than previous works.

**18. [k-fingerprinting: a Robust Scalable Website Fingerprinting Technique](https://openalex.org/W2269460187)**

> Our technique, k-fingerprinting, performs better than current state-of-the-art attacks even against website fingerprinting defenses, and we show that it is possible to launch a website fingerprinting attack in the face of a large amount of noisy data.

**19. [PhaseNet 2.0: Phase Unwrapping of Noisy Data Based on Deep Learning Approach](https://openalex.org/W3010584812)**

> The proposed method, unlike our previous approach PhaseNet, does not require post-processing, highly robust to noise, accurately unwraps the phase even at the severe noise level of -5 dB, and can unwrap the phase maps even at relatively high dynamic ranges.
