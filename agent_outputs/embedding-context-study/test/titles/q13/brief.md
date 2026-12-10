# What fusion strategies preserve prediction quality under incomplete sensor modalities?

## Findings

“While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.” [W4289550913](https://openalex.org/W4289550913)

“Our results in multiple chemical translation and molecular property prediction tasks demonstrate that proper tokenization has a significant impact on prediction quality.” [W4378715362](https://openalex.org/W4378715362)

“Our approach combats the weaknesses of previous approaches by utilizing additional sensors and exploiting their complementary characteristics.” [W4285083380](https://openalex.org/W4285083380)

## Research directions

Compare Attend and Discriminate with State-of-the-Art, measuring More discriminative features for human activity recognition using wearable sensors. [W3144294392](https://openalex.org/W3144294392)

Compare SVIn2 with Previous approaches, measuring Combating the weaknesses of previous approaches by utilizing additional sensors and exploiting their complementary characteristics. [W4285083380](https://openalex.org/W4285083380)

## Open questions

- What is the impact of combining different sensor modalities on the accuracy of state-of-the-art LiDAR-inertial or visual-inertial odometry?
- How does the proposed adaptive gating weights strategy in the context-aware multi-modal network improve depth completion?

## Source excerpts

**1. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.

**2. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> We evaluate the effectiveness of COCOA against eight recently introduced state-of-the-art self-supervised models, and two supervised baselines across five public datasets.

**3. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> To address this issue, in this paper, we propose a novel unified multi-modal image synthesis method for missing modality imputation.

**4. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> To this end, we specifically design a Commonality- and Discrepancy-Sensitive Encoder for the generator to exploit both modality-invariant and specific information contained in input modalities.

**5. [Improving the quality of chemical language model outcomes with atom-in-SMILES tokenization](https://openalex.org/W4378715362)**

> To address this issue, we developed the atom-in-SMILES tokenization scheme that eliminates ambiguities in the generic nature of SMILES tokens.

**6. [Improving the quality of chemical language model outcomes with atom-in-SMILES tokenization](https://openalex.org/W4378715362)**

> Our results in multiple chemical translation and molecular property prediction tasks demonstrate that proper tokenization has a significant impact on prediction quality.

**7. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> We show that the gyroscope bias, not accounted for in [1], significantly affects the performance of the method.

**8. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> Compared to the original method, the new approach now models the gyroscope bias and is robust to it.

**9. [A Comprehensive Review on Deep Learning-Based Data Fusion](https://openalex.org/W4404787824)**

> However, the volume and complexity of heterogeneous data present substantial processing challenges.

**10. [A Comprehensive Review on Deep Learning-Based Data Fusion](https://openalex.org/W4404787824)**

> These techniques combine data from multiple sources to provide a comprehensive and accurate representation of information, which is critical in number of fields.

**11. [A Review of Multi-Sensor Fusion SLAM Systems Based on 3D LIDAR](https://openalex.org/W4282830511)**

> However, the LIDAR-based SLAM system will degenerate and affect the localization and mapping effects in extreme environments with high dynamics or sparse features.

**12. [Attend and Discriminate: Beyond the State-of-the-Art for Human Activity Recognition Using Wearable Sensors](https://openalex.org/W3144294392)**

> We propose: i) learning to exploit the latent relationships between multi-channel sensor modalities and specific activities; ii) investigating the effectiveness of data-agnostic augmentation for multi-modal sensor data streams to regularize deep HAR models; and iii) incorporating a classification loss criterion to encourage minimal intra-class representation differences whilst maximising inter-class differences to achieve more discriminative features.

**13. [R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual Tightly-Coupled State Estimator and Mapping](https://openalex.org/W3181051035)**

> Taking advantage of measurements from all individual sensors, our algorithm is robust enough to various visual failure, LiDAR-degenerated scenarios, and is able to run in real time on an on-board computation platform, as shown by extensive experiments conducted in indoor, outdoor, and mixed environments of different scale (see attached video).

**14. [R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual Tightly-Coupled State Estimator and Mapping](https://openalex.org/W3181051035)**

> Moreover, the results show that our proposed framework can improve the accuracy of state-of-the-art LiDAR-inertial or visual-inertial odometry.

**15. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.

**16. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> In this article, we survey thoroughly the research efforts taken in this field and strive to provide a concise but complete review of the related work.

**17. [Adaptive Context-Aware Multi-Modal Network for Depth Completion](https://openalex.org/W3080631149)**

> The proposed strategy preserves the original information for one modality and also absorbs complementary information from the other through learning the adaptive gating weights.

**18. [Profiling Prediction of Kinase Inhibitors: Toward the Virtual Assay](https://openalex.org/W2556014018)**

> High quality (AUC > 0.7) was achieved for ∼200 kinases by (1) combining open with proprietary data, (2) choosing Random Forest over alternative tested Machine Learning methods, and (3) balancing the training data sets.

**19. [Profiling Prediction of Kinase Inhibitors: Toward the Virtual Assay](https://openalex.org/W2556014018)**

> The prediction quality was further improved by employing experimental bioactivity fingerprints of a small kinase subset.

**20. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> The overall classification rate of the developed real-time system is shown to be >97%, which is at least 9% higher than when each sensing modality is used individually.

**21. [Stress Detection Using Wearable Physiological and Sociometric Sensors](https://openalex.org/W2368514363)**

> Our experimental results show that by combining the measurements from both sensor systems, we could accurately discriminate between stressful and neutral situations during a controlled Trier social stress test (TSST).

**22. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> Our approach combats the weaknesses of previous approaches by utilizing additional sensors and exploiting their complementary characteristics.

**23. [Wearable Camera- and Accelerometer-Based Fall Detection on Portable Devices](https://openalex.org/W2290180986)**

> Moreover, a camera provides an abundance of information, and the results presented here show that fusing camera and accelerometer data not only increases the detection rate, but also decreases the number of false alarms compared to only accelerometer-based or only camera-based systems.

**24. [Wearable Camera- and Accelerometer-Based Fall Detection on Portable Devices](https://openalex.org/W2290180986)**

> Experimental results show that the proposed method outperforms using original HOG and modified HOG, and provides lower false positive rates for the camera-based detection.

**25. [Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition](https://openalex.org/W2270470215)**

> Our results show that the framework can be applied to homogeneous sensor modalities, but can also fuse multimodal sensors to improve performance.
