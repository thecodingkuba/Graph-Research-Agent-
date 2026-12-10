# How can density-based clustering recover irregularly shaped groups in noisy data?

## Findings

“In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).” [W2996027253](https://openalex.org/W2996027253)

“It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.” [W4385757408](https://openalex.org/W4385757408)

“Clustering is performed using a DBSCAN-like approach based on k nearest neighbor graph traversals through dense observations.” [W2779640815](https://openalex.org/W2779640815)

“RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.” [W2779640815](https://openalex.org/W2779640815)

“Clustering approach by fast search and find of density peaks and density-based spatial clustering of applications with noise, and so many other methods are reported to be capable of completing this task but are limited by their computation time of mutual distances between points or patterns.” [W2549636757](https://openalex.org/W2549636757)

## Research directions

Compare KNN-BLOCK DBSCAN with ρ-approximate DBSCAN and AnyDBC, measuring high accuracy and outperforms other variants of DBSCAN. [W2996027253](https://openalex.org/W2996027253) [W2779640815](https://openalex.org/W2779640815)

Compare RNN-DBSCAN with DBSCAN, measuring preferable in two aspects. [W2779640815](https://openalex.org/W2779640815)

## Open questions

- How does the density-based clustering approach by fast search and find of density peaks handle irregularly shaped groups in noisy data?
- What are the specific advantages of KNN-BLOCK DBSCAN over ρ-approximate DBSCAN and AnyDBC in terms of accuracy and efficiency?

## Source excerpts

**1. [Robust Multi-View Clustering With Noisy Correspondence](https://openalex.org/W4400524870)**

> This assumption is unrealistic in many real-world scenarios, where noise, occlusion, or sensor differences can inevitably cause misaligned data.

**2. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> In this article, a simple but fast approximate DBSCAN, namely, KNN-BLOCK DBSCAN, is proposed based on two findings: 1) the problem of identifying whether a point is a core point or not is, in fact, a kNN problem and 2) a point has a similar density distribution to its neighbors, and neighbor points are highly possible to be the same type (core point, border point, or noise).

**3. [KNN-BLOCK DBSCAN: Fast Clustering for Large-Scale Data](https://openalex.org/W2996027253)**

> The experimental results show that KNN-BLOCK DBSCAN is an effective approximate DBSCAN algorithm with high accuracy, and outperforms other current variants of DBSCAN, including ρ-approximate DBSCAN and AnyDBC.

**4. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> It is based on the fact that an object and its local neighbors have similar distribution and they have high possibility of belonging to the same class.

**5. [A Fast Granular-Ball-Based Density Peaks Clustering Algorithm for Large-Scale Data](https://openalex.org/W4385757408)**

> It has been introduced into supervised learning by Xia et al.

**6. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> Clustering is performed using a DBSCAN-like approach based on k nearest neighbor graph traversals through dense observations.

**7. [RNN-DBSCAN: A Density-Based Clustering Algorithm Using Reverse Nearest Neighbor Density Estimates](https://openalex.org/W2779640815)**

> RNN-DBSCAN is preferable to the popular density-based clustering algorithm DBSCAN in two aspects.

**8. [Affective Image Content Analysis: Two Decades Review and New Perspectives](https://openalex.org/W3174134652)**

> We then summarize and compare the representative approaches on (1) emotion feature extraction, including both handcrafted and deep features, (2) learning methods on dominant emotion recognition, personalized emotion prediction, emotion distribution learning, and learning from noisy data or few labels, and (3) AICA based applications.

**9. [k-fingerprinting: a Robust Scalable Website Fingerprinting Technique](https://openalex.org/W2269460187)**

> Our technique, k-fingerprinting, performs better than current state-of-the-art attacks even against website fingerprinting defenses, and we show that it is possible to launch a website fingerprinting attack in the face of a large amount of noisy data.

**10. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> Learning graphs from data automatically have shown encouraging performance on clustering and semisupervised learning tasks.

**11. [Robust Graph Learning From Noisy Data](https://openalex.org/W2904965361)**

> However, real data are often corrupted, which may cause the learned graph to be inexact or unreliable.

**12. [Gene regulatory network inference from sparsely sampled noisy data](https://openalex.org/W3100379134)**

> Benchmarked with both real and simulated time-series data covering many different gene regulatory networks, BINGO clearly and consistently outperforms state-of-the-art methods.

**13. [Gene regulatory network inference from sparsely sampled noisy data](https://openalex.org/W3100379134)**

> While time series data are nowadays widely available, they are typically noisy, with low sampling frequency and overall small number of samples.

**14. [Earthquake transformer—an attentive deep-learning model for simultaneous earthquake detection and phase picking](https://openalex.org/W3047855151)**

> Performing these two related tasks in tandem improves model performance in each individual task by combining information in phases and in the full waveform of earthquake signals by using a hierarchical attention mechanism.

**15. [A Fast Density and Grid Based Clustering Method for Data With Arbitrary Shapes and Noise](https://openalex.org/W2549636757)**

> Clustering approach by fast search and find of density peaks and density-based spatial clustering of applications with noise, and so many other methods are reported to be capable of completing this task but are limited by their computation time of mutual distances between points or patterns.

**16. [A Fast Density and Grid Based Clustering Method for Data With Arbitrary Shapes and Noise](https://openalex.org/W2549636757)**

> Without the calculation of mutual distances, this paper presents an alternative method to fulfill clustering of data with any shape and noise even faster and with more efficiency.
