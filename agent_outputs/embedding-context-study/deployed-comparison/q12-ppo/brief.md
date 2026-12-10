# How do multimodal models combine measurements when one sensor is unreliable or missing?

## Findings

“MultiVI creates a joint representation that allows an analysis of all modalities included in the multiomic input data, even for cells for which one or more modalities are missing.” [W4382632237](https://openalex.org/W4382632237)

“We develop a Long Short-Term Memory (LSTM) network framework to support training of a deep learning model on human activity data, which is acquired in both real-world and controlled environments.” [W2940096514](https://openalex.org/W2940096514)

“We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.” [W2940096514](https://openalex.org/W2940096514)

“The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.” [W2979637742](https://openalex.org/W2979637742)

“The feature-level fusion of RGB and inertial sensors provides the overall best performance for the proposed system, with an accuracy rate of 97.6%.” [W2946490545](https://openalex.org/W2946490545)

## Research directions

Compare sensor fusion with single sensor, measuring improved classification performance or recognition accuracy. [W2940096514](https://openalex.org/W2940096514) [W2979637742](https://openalex.org/W2979637742)

Compare feature-level fusion with single sensor, measuring overall best performance for human activity recognition. [W2946490545](https://openalex.org/W2946490545)

## Open questions

- How does the combination of RGB and inertial sensors improve human activity recognition accuracy?
- What is the impact of using multiple Kinect sensors in human skeleton tracking?

## Source excerpts

**1. [MultiVI: deep generative model for the integration of multimodal data](https://openalex.org/W4382632237)**

> MultiVI creates a joint representation that allows an analysis of all modalities included in the multiomic input data, even for cells for which one or more modalities are missing.

**2. [Bayesian estimation of cell type–specific gene expression with prior derived from single-cell data](https://openalex.org/W3145087249)**

> To address these issues while maintaining the unique advantages of each data type, we develop a Bayesian method (bMIND) to integrate bulk and scRNA-seq data.

**3. [Bayesian estimation of cell type–specific gene expression with prior derived from single-cell data](https://openalex.org/W3145087249)**

> With current technologies, scRNA-seq data are known to be noisy.

**4. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We develop a Long Short-Term Memory (LSTM) network framework to support training of a deep learning model on human activity data, which is acquired in both real-world and controlled environments.

**5. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**6. [A combined approach for single-cell mRNA and intracellular protein expression analysis](https://openalex.org/W3164706810)**

> SPARC presents a state-of-the-art co-profiling method that overcomes current limitations in throughput and protein localization, including removing the need for cell fixation.

**7. [Identification and removal of contaminating microbial DNA from PCR reagents: impact on low-biomass microbiome analyses](https://openalex.org/W2899356484)**

> Decontamination of PCR master mixes may have the potential to improve the sensitivity and accuracy of low-biomass microbiome studies.

**8. [Identification and removal of contaminating microbial DNA from PCR reagents: impact on low-biomass microbiome analyses](https://openalex.org/W2899356484)**

> Here, we identified the PCR master mix as the primary source of contamination, and showed that enzymatic removal of the contamination drastically reduced the blank signal and improved precision.

**9. [Robust Vision-Based Relative-Localization Approach Using an RGB-Depth Camera and LiDAR Sensor Fusion](https://openalex.org/W2344923532)**

> With the proposed approach, a target's three-dimensional (3-D) and 2-D position information is measured with an RGB-D camera and LiDAR sensor, respectively, to find the location of a target by incorporating visual-tracking algorithms, depth information of the structured light sensor, and a low-level vision-LiDAR fusion algorithm, e.g., extrinsic calibration.

**10. [Benchmarking atlas-level data integration in single-cell genomics](https://openalex.org/W4225598893)**

> To guide integration method choice, we benchmarked 68 method and preprocessing combinations on 85 batches of gene expression, chromatin accessibility and simulation data from 23 publications, altogether representing >1.2 million cells distributed in 13 atlas-level integration tasks.

**11. [Benchmarking atlas-level data integration in single-cell genomics](https://openalex.org/W4225598893)**

> We evaluated methods according to scalability, usability and their ability to remove batch effects while retaining biological variation using 14 evaluation metrics.

**12. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**13. [From Data Acquisition to Data Fusion: A Comprehensive Review and a Roadmap for the Identification of Activities of Daily Living Using Mobile Devices](https://openalex.org/W2258703375)**

> Sensor data fusion techniques are used to consolidate the data collected from several sensors, increasing the reliability of the algorithms for the identification of the different activities.

**14. [From Data Acquisition to Data Fusion: A Comprehensive Review and a Roadmap for the Identification of Activities of Daily Living Using Mobile Devices](https://openalex.org/W2258703375)**

> The main purpose of this paper is to present an overview of the state of the art to identify examples of sensor data fusion techniques that can be applied to the sensors available in mobile devices aiming to identify activities of daily living (ADLs).

**15. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> A simple way to solve this problem is to use multiple Kinect sensors in a workspace and combine the measurements from the different sensors.

**16. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> In this research, we developed a human skeleton tracking system using the Kalman filter framework, in which multiple Kinect sensors are used to correct inaccurate tracking data from a single Kinect sensor.

**17. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> A decision-level fusion is then performed.

**18. [A General Approach to Spatiotemporal Calibration in Multisensor Systems](https://openalex.org/W2325922889)**

> This work presents a general and principled approach to joint estimation of temporal offsets and spatial transformations between sensors.

**19. [A General Approach to Spatiotemporal Calibration in Multisensor Systems](https://openalex.org/W2325922889)**

> The derivation is presented without relying on unique properties of specific sensors and, therefore, represents the first general technique for temporal calibration in robotics.

**20. [Robust Human Activity Recognition Using Multimodal Feature-Level Fusion](https://openalex.org/W2946490545)**

> The feature-level fusion of RGB and inertial sensors provides the overall best performance for the proposed system, with an accuracy rate of 97.6%.

**21. [Robust Human Activity Recognition Using Multimodal Feature-Level Fusion](https://openalex.org/W2946490545)**

> Due to the complementary trait of the data obtained from the camera and inertial sensors, the utilization of multiple sensing modalities for accurate recognition of human actions is gradually increasing.

**22. [Deep learning based human activity recognition (HAR) using wearable sensor data](https://openalex.org/W3216463631)**

> Recently deep learning-based methods have become popular for human activity recognition because they use representation learning techniques that can automatically generate optimal features from raw input data generated from sensors without any human intervention and can identify hidden patterns in data.

**23. [Deep learning based human activity recognition (HAR) using wearable sensor data](https://openalex.org/W3216463631)**

> This model was successfully validated on WISDM dataset and produced accuracy that is suggestively better than other state-of-the-art deep neural network models such as Inception Time and DeepConvLSTM created using AutoML.
