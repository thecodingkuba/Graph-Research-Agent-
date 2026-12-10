# How do microscopy pipelines link individual cells over time when objects overlap or divide?

## Findings

“RESULTS: To overcome this challenge, we enhanced a microfluidic cell-culture device and developed an image analysis pipeline for robust lineage reconstruction.” [W2588998333](https://openalex.org/W2588998333)

“This allowed simultaneous tracking of many cells over multiple generations, and revealed that cells expand exponentially throughout their cell cycle.” [W2588998333](https://openalex.org/W2588998333)

“This paper presents a method for segmentation of clustered partially overlapping objects with a shape that can be approximated using an ellipse.” [W1939349075](https://openalex.org/W1939349075)

“The method utilizes silhouette images, which means that it requires only that the foreground (objects) and background can be distinguished from each other.” [W1939349075](https://openalex.org/W1939349075)

“One of the major segmentation challenges is overlapping of cytoplasm, which has not been well-addressed in previous studies.” [W2512138407](https://openalex.org/W2512138407)

## Research directions

Compare enhanced microfluidic cell-culture device and image analysis pipeline with unenhanced microfluidic cell-culture device, measuring robust lineage reconstruction of many cells over multiple generations, revealing that cells expand exponentially throughout their cell cycle. [W2588998333](https://openalex.org/W2588998333)

Compare learning-based method with robust shape priors with no learning-based method, measuring segmentation of individual cells in Pap smear images, supporting automatic monitoring of changes in cells. [W2512138407](https://openalex.org/W2512138407)

## Open questions

- How does the combinatorial multi-furcation dynamics observed in mouse gastrulation affect the commitment and sorting mechanisms of organoid cell fate dynamics?
- What is the impact of the conveyor belt picture on the understanding of cell differentiation in the regenerating lung, and how does it differ from the "commit-then-sort" model?

## Source excerpts

**1. [Shaping bacterial population behavior through computer-interfaced control of individual cells](https://openalex.org/W2767587403)**

> Investigating such behavior in detail requires measuring and controlling populations at the single-cell level alongside precisely specified interactions and environmental characteristics.

**2. [Long-term microfluidic tracking of coccoid cyanobacterial cells reveals robust control of division timing](https://openalex.org/W2588998333)**

> RESULTS: To overcome this challenge, we enhanced a microfluidic cell-culture device and developed an image analysis pipeline for robust lineage reconstruction.

**3. [Long-term microfluidic tracking of coccoid cyanobacterial cells reveals robust control of division timing](https://openalex.org/W2588998333)**

> This allowed simultaneous tracking of many cells over multiple generations, and revealed that cells expand exponentially throughout their cell cycle.

**4. [Segmentation of Overlapping Elliptical Objects in Silhouette Images](https://openalex.org/W1939349075)**

> This paper presents a method for segmentation of clustered partially overlapping objects with a shape that can be approximated using an ellipse.

**5. [Segmentation of Overlapping Elliptical Objects in Silhouette Images](https://openalex.org/W1939349075)**

> The method utilizes silhouette images, which means that it requires only that the foreground (objects) and background can be distinguished from each other.

**6. [TrajectoryNet: A Dynamic Optimal Transport Network for Modeling Cellular Dynamics](https://openalex.org/W3006560095)**

> We show how this is particularly applicable for studying cellular dynamics in data from single-cell RNA sequencing (scRNA-seq) technologies, and that TrajectoryNet improves upon recently proposed static optimal transport-based models that can be used for interpolating cellular distributions.

**7. [TrajectoryNet: A Dynamic Optimal Transport Network for Modeling Cellular Dynamics](https://openalex.org/W3006560095)**

> However, these methods cannot model continuous dynamics and non-linear paths that entities can take in these systems.

**8. [Accurate Cervical Cell Segmentation from Overlapping Clumps in Pap Smear Images](https://openalex.org/W2512138407)**

> One of the major segmentation challenges is overlapping of cytoplasm, which has not been well-addressed in previous studies.

**9. [Accurate Cervical Cell Segmentation from Overlapping Clumps in Pap Smear Images](https://openalex.org/W2512138407)**

> To tackle the overlapping issue, this paper proposes a learning-based method with robust shape priors to segment individual cell in Pap smear images to support automatic monitoring of changes in cells, which is a vital prerequisite of early detection of cervical cancer.

**10. [Continuous Dice Coefficient: a Method for Evaluating Probabilistic Segmentations](https://openalex.org/W2798305197)**

> Methods We extend the definition of the classical Dice coefficient (DC) overlap to facilitate the direct comparison of a ground truth binary image with a probabilistic map.

**11. [Continuous Dice Coefficient: a Method for Evaluating Probabilistic Segmentations](https://openalex.org/W2798305197)**

> We call the extended method continuous Dice coefficient (cDC) and show that 1) cDC ≤1 and cDC = 1 if-and-only-if the structures’ overlap is complete, and; 2) cDC is monotonically decreasing with the amount of overlap.

**12. [Single-cell division tracing and transcriptomics reveal cell types and differentiation paths in the regenerating lung](https://openalex.org/W4392886361)**

> We uncover cell types, including Krt13+ basal and Krt15+ club cells, detect an intermediate cell state between basal and goblet cells, reveal goblet cells as actively dividing progenitor cells, and provide evidence that adventitial fibroblasts act as supporting cells in epithelial regeneration.

**13. [A single-embryo, single-cell time-resolved model for mouse gastrulation](https://openalex.org/W3159883015)**

> Here, we introduce a temporal model for mouse gastrulation, consisting of data from 153 individually sampled embryos spanning 36 h of molecular diversification.

**14. [A single-embryo, single-cell time-resolved model for mouse gastrulation](https://openalex.org/W3159883015)**

> However, for most lineages, we observe combinatorial multi-furcation dynamics rather than hierarchical transcriptional transitions.

**15. [Organoid cell fate dynamics in space and time](https://openalex.org/W4385971475)**

> This "commit-then-sort" model contrasts with the conventional conveyor belt picture, where cells differentiate by moving up the crypt-villus axis and hence raises new questions about the underlying commitment and sorting mechanisms.

**16. [Bin2cell reconstructs cells from high resolution Visium HD data](https://openalex.org/W4402348973)**

> Bin2cell reconstructs cells from the highest resolution data (2 μm bins) by leveraging morphology image segmentation and gene expression information.

**17. [Bin2cell reconstructs cells from high resolution Visium HD data](https://openalex.org/W4402348973)**

> Probe design functionality is available at https://github.com/Teichlab/gene2probe.
