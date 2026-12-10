# What fusion strategies preserve prediction quality under incomplete sensor modalities?

## Findings

“We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.” [W2940096514](https://openalex.org/W2940096514)

“The proposed strategy preserves the original information for one modality and also absorbs complementary information from the other through learning the adaptive gating weights.” [W3080631149](https://openalex.org/W3080631149)

“While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.” [W4289550913](https://openalex.org/W4289550913)

“The data collected in this work are continuous activity streams from FMCW radar and three wearable inertial sensors on the wrist, waist, and ankle.” [W2979637742](https://openalex.org/W2979637742)

“The feature-level fusion of RGB and inertial sensors provides the overall best performance for the proposed system, with an accuracy rate of 97.6%.” [W2946490545](https://openalex.org/W2946490545)

## Research directions

Compare Introducing adaptive gating weights to learn from multi-modal sensor data with Using fixed weights for sensor fusion, measuring Preservation of original information and absorption of complementary information from different modalities, leading to improved performance. [W2940096514](https://openalex.org/W2940096514) [W3080631149](https://openalex.org/W3080631149) [W4289550913](https://openalex.org/W4289550913)

Compare Implementing soft feature fusion between wearable sensors and radar data with Hard-fusion methods using confusion matrices, measuring Enhanced classification rate and robustness of the system. [W2979637742](https://openalex.org/W2979637742) [W2246021102](https://openalex.org/W2246021102)

## Open questions

- What is the impact of varying the adaptive gating weights on the performance of multimodal sensor fusion?
- How does the proposed COCOA model compare to other self-supervised methods in terms of learning quality representations from multisensor data?

## Source excerpts

**1. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**2. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> By analyzing the accuracy of each sensor on different types of activity, we elaborate custom weights for multimodal sensor fusion that reflect the characteristic of individual activities.

**3. [Adaptive Context-Aware Multi-Modal Network for Depth Completion](https://openalex.org/W3080631149)**

> Furthermore, considering the mutli-modality of input data, we exploit the graph propagation on the two modalities respectively to extract multi-modal representations.

**4. [Adaptive Context-Aware Multi-Modal Network for Depth Completion](https://openalex.org/W3080631149)**

> The proposed strategy preserves the original information for one modality and also absorbs complementary information from the other through learning the adaptive gating weights.

**5. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.

**6. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> We evaluate the effectiveness of COCOA against eight recently introduced state-of-the-art self-supervised models, and two supervised baselines across five public datasets.

**7. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The data collected in this work are continuous activity streams from FMCW radar and three wearable inertial sensors on the wrist, waist, and ankle.

**8. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**9. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> The overall classification rate of the developed real-time system is shown to be >97%, which is at least 9% higher than when each sensing modality is used individually.

**10. [Robust Human Activity Recognition Using Multimodal Feature-Level Fusion](https://openalex.org/W2946490545)**

> The feature-level fusion of RGB and inertial sensors provides the overall best performance for the proposed system, with an accuracy rate of 97.6%.

**11. [A Survey of Visual SLAM in Dynamic Environment: The Evolution From Geometric to Semantic Approaches](https://openalex.org/W4400111956)**

> Advancements in artificial intelligence (AI) and deep learning are propelling SLAM toward the enhanced management of these dynamics.

**12. [A Survey of Visual SLAM in Dynamic Environment: The Evolution From Geometric to Semantic Approaches](https://openalex.org/W4400111956)**

> In addition, the survey explores cutting-edge multisensor fusion strategies that substantially improve SLAM’s robustness and precision in intricate environments.

**13. [Attend and Discriminate: Beyond the State-of-the-Art for Human Activity Recognition Using Wearable Sensors](https://openalex.org/W3144294392)**

> We propose: i) learning to exploit the latent relationships between multi-channel sensor modalities and specific activities; ii) investigating the effectiveness of data-agnostic augmentation for multi-modal sensor data streams to regularize deep HAR models; and iii) incorporating a classification loss criterion to encourage minimal intra-class representation differences whilst maximising inter-class differences to achieve more discriminative features.

**14. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> The developed real-time system features robust initialization, loop-closing, and relocalization capabilities, which make the system reliable in the presence of haze, blurriness, low light, and lighting variations, typically observed in underwater scenarios.

**15. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> In particular, we use (1) acoustic range information for improved reconstruction and localization, thanks to the reliable distance measurement; (2) depth information from water-pressure sensor for robust initialization, refining the scale, and assisting to limit the drift in the tightly-coupled integration.

**16. [VILENS: Visual, Inertial, Lidar, and Leg Odometry for All-Terrain Legged Robots](https://openalex.org/W3178901079)**

> The key novelty is the tight fusion of four different sensor modalities to achieve reliable operation when the individual sensors would otherwise produce degenerate estimation.

**17. [VILENS: Visual, Inertial, Lidar, and Leg Odometry for All-Terrain Legged Robots](https://openalex.org/W3178901079)**

> This bias is observable because of the tight fusion of this preintegrated velocity factor with vision, lidar, and inertial measurement unit (IMU) factors.

**18. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> Therefore, we introduce a new method to automatically estimate this bias.

**19. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> Compared to the original method, the new approach now models the gyroscope bias and is robust to it.

**20. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.

**21. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> In this article, we survey thoroughly the research efforts taken in this field and strive to provide a concise but complete review of the related work.

**22. [Deep learning analysis of mobile physiological, environmental and location sensor data for emotion detection](https://openalex.org/W2898242330)**

> It merges local interaction of three sensor modalities: on-body, environmental and location into global model that represents signal dynamics along with the temporal relationships of each modality.

**23. [Hi-Net: Hybrid-Fusion Network for Multi-Modal MR Image Synthesis](https://openalex.org/W3007486523)**

> Fusing this multi-modal data has proven particularly effective for boosting model performance in many tasks.

**24. [Hi-Net: Hybrid-Fusion Network for Multi-Modal MR Image Synthesis](https://openalex.org/W3007486523)**

> However, due to poor data quality and frequent patient dropout, collecting all modalities for every patient remains a challenge.
