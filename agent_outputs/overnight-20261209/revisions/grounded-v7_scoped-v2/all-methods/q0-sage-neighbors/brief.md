# Which methods align deformable anatomical images while preserving plausible spatial transformations?

## Findings

“Our approach estimates globally optimized (i.e., bundle adjusted) poses in real time, supports robust tracking with recovery from gross tracking failures (i.e., relocalization), and re-estimates the 3D model in real time to ensure global consistency, all within a single framework.” [W2336961836](https://openalex.org/W2336961836)

## Research directions

Compare RDS-SLAM with ORB-SLAM3, measuring robust tracking and mapping in dynamic environments in real-time. [W3120564201](https://openalex.org/W3120564201)

## Open questions

- What are the specific advantages of the semantic threads in RDS-SLAM over ORB-SLAM3?
- How does the parallel operation of the tracking thread and the semantic-based optimization thread improve the robustness of tracking and mapping in dynamic environments?

## Source excerpts

**1. [BundleFusion: Real-Time Globally Consistent 3D Reconstruction Using On-the-Fly Surface Reintegration](https://openalex.org/W2336961836)**

> Our approach estimates globally optimized (i.e., bundle adjusted) poses in real time, supports robust tracking with recovery from gross tracking failures (i.e., relocalization), and re-estimates the 3D model in real time to ensure global consistency, all within a single framework.

**2. [DynaSLAM: Tracking, Mapping, and Inpainting in Dynamic Scenes](https://openalex.org/W2808571300)**

> DynaSLAM is robust in dynamic scenarios for monocular, stereo, and RGB-D configurations.

**3. [DynaSLAM: Tracking, Mapping, and Inpainting in Dynamic Scenes](https://openalex.org/W2808571300)**

> And it also estimates a map of the static parts of the scene, which is a must for long-term applications in real-world environments.

**4. [RDS-SLAM: Real-Time Dynamic SLAM Using Semantic Segmentation Methods](https://openalex.org/W3120564201)**

> In this paper, we present RDS-SLAM, a real-time visual dynamic SLAM algorithm that is built on ORB-SLAM3 and adds a semantic thread and a semantic-based optimization thread for robust tracking and mapping in dynamic environments in real-time.

**5. [RDS-SLAM: Real-Time Dynamic SLAM Using Semantic Segmentation Methods](https://openalex.org/W3120564201)**

> These novel threads run in parallel with the others, and therefore the tracking thread does not need to wait for the semantic information anymore.

**6. [DynaSLAM II: Tightly-Coupled Multi-Object Tracking and SLAM](https://openalex.org/W3093324477)**

> We present in this paper DynaSLAM II, a visual SLAM system for stereo and RGB-D camera configurations that tightly integrates the multi-object tracking capability.

**7. [DynaSLAM II: Tightly-Coupled Multi-Object Tracking and SLAM](https://openalex.org/W3093324477)**

> We demonstrate that tracking dynamic objects does not only provide rich clues for scene understanding but can be also beneficial for camera tracking.
