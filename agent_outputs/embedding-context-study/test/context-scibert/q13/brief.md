# What fusion strategies preserve prediction quality under incomplete sensor modalities?

## Findings

“The overall classification rate of the developed real-time system is shown to be >97%, which is at least 9% higher than when each sensing modality is used individually.” [W2246021102](https://openalex.org/W2246021102)

“We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.” [W2940096514](https://openalex.org/W2940096514)

“The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.” [W2979637742](https://openalex.org/W2979637742)

“The developed hybrid-fusion approach is capable of stabilizing the classification performance among different participants in terms of reducing accuracy variance of up to 18.1% and increasing minimum, worst-case accuracy up to 16.2%.” [W2979637742](https://openalex.org/W2979637742)

“The GMU learns to decide how modalities influence the activation of the unit using multiplicative gates.” [W2587372848](https://openalex.org/W2587372848)

## Research directions

Compare Bi-LSTM Network with wearable sensors and radar data, measuring stabilizing the classification performance among different participants in terms of reducing accuracy variance and increasing minimum, worst. [W2979637742](https://openalex.org/W2979637742)

Compare Unified Multi-Modal Image Synthesis with any combination of available ones, measuring overall takes a generative adversarial architecture, which aims to synthesize missing modalities from any combination of available ones with. [W4400411373](https://openalex.org/W4400411373)

## Open questions

- What is the impact of sensor fusion on the accuracy of multimodal human activity recognition systems?
- How does the use of deep learning models affect the prediction quality of multimodal sensor fusion in clinical applications?

## Source excerpts

**1. [Modal-nexus auto-encoder for multi-modality cellular data integration and imputation](https://openalex.org/W4403519940)**

> Heterogeneous feature spaces and technical noise hinder the cellular data integration and imputation.

**2. [Modal-nexus auto-encoder for multi-modality cellular data integration and imputation](https://openalex.org/W4403519940)**

> The high cost of obtaining matched data across modalities further restricts analysis.

**3. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> A decision-level fusion is then performed.

**4. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> The overall classification rate of the developed real-time system is shown to be >97%, which is at least 9% higher than when each sensing modality is used individually.

**5. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We develop a Long Short-Term Memory (LSTM) network framework to support training of a deep learning model on human activity data, which is acquired in both real-world and controlled environments.

**6. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**7. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> Our method overall takes a generative adversarial architecture, which aims to synthesize missing modalities from any combination of available ones with a single model.

**8. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> The incorporation of both types of information facilitates the generation of images with consistent anatomy and realistic details of the desired distribution.

**9. [Unified Multi-Modal Landmark Tracking for Tightly Coupled Lidar-Visual-Inertial Odometry](https://openalex.org/W3098410961)**

> In these conditions, our factor graph naturally uses the best information available from each sensor modality without any hard switches.

**10. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.

**11. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Secondly, the state-of-the-art algorithms of different multi-sensor fusion algorithms are given.

**12. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**13. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The developed hybrid-fusion approach is capable of stabilizing the classification performance among different participants in terms of reducing accuracy variance of up to 18.1% and increasing minimum, worst-case accuracy up to 16.2%.

**14. [Stress Detection Using Wearable Physiological and Sociometric Sensors](https://openalex.org/W2368514363)**

> Our experimental results show that by combining the measurements from both sensor systems, we could accurately discriminate between stressful and neutral situations during a controlled Trier social stress test (TSST).

**15. [Adaptive Context-Aware Multi-Modal Network for Depth Completion](https://openalex.org/W3080631149)**

> The proposed strategy preserves the original information for one modality and also absorbs complementary information from the other through learning the adaptive gating weights.

**16. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.

**17. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> We evaluate the effectiveness of COCOA against eight recently introduced state-of-the-art self-supervised models, and two supervised baselines across five public datasets.

**18. [VILENS: Visual, Inertial, Lidar, and Leg Odometry for All-Terrain Legged Robots](https://openalex.org/W3178901079)**

> The key novelty is the tight fusion of four different sensor modalities to achieve reliable operation when the individual sensors would otherwise produce degenerate estimation.

**19. [VILENS: Visual, Inertial, Lidar, and Leg Odometry for All-Terrain Legged Robots](https://openalex.org/W3178901079)**

> This bias is observable because of the tight fusion of this preintegrated velocity factor with vision, lidar, and inertial measurement unit (IMU) factors.

**20. [Gated Multimodal Units for Information Fusion](https://openalex.org/W2587372848)**

> The Gated Multimodal Unit (GMU) model is intended to be used as an internal unit in a neural network architecture whose purpose is to find an intermediate representation based on a combination of data from different modalities.

**21. [Gated Multimodal Units for Information Fusion](https://openalex.org/W2587372848)**

> The GMU learns to decide how modalities influence the activation of the unit using multiplicative gates.

**22. [A comprehensive investigation of multimodal deep learning fusion strategies for breast cancer classification](https://openalex.org/W4403343918)**

> Given the intricate nature of natural phenomena, relying on the features of a single modality is seldom sufficient for comprehensive analysis.

**23. [A comprehensive investigation of multimodal deep learning fusion strategies for breast cancer classification](https://openalex.org/W4403343918)**

> Therefore, it is possible to guarantee medical relevance and achieve improved clinical outcomes by combining several modalities.

**24. [A Comprehensive Review on Deep Learning-Based Data Fusion](https://openalex.org/W4404787824)**

> However, the volume and complexity of heterogeneous data present substantial processing challenges.

**25. [A Comprehensive Review on Deep Learning-Based Data Fusion](https://openalex.org/W4404787824)**

> These techniques combine data from multiple sources to provide a comprehensive and accurate representation of information, which is critical in number of fields.

**26. [A Review of Multi-Sensor Fusion SLAM Systems Based on 3D LIDAR](https://openalex.org/W4282830511)**

> However, the LIDAR-based SLAM system will degenerate and affect the localization and mapping effects in extreme environments with high dynamics or sparse features.

**27. [Attend and Discriminate: Beyond the State-of-the-Art for Human Activity Recognition Using Wearable Sensors](https://openalex.org/W3144294392)**

> We propose: i) learning to exploit the latent relationships between multi-channel sensor modalities and specific activities; ii) investigating the effectiveness of data-agnostic augmentation for multi-modal sensor data streams to regularize deep HAR models; and iii) incorporating a classification loss criterion to encourage minimal intra-class representation differences whilst maximising inter-class differences to achieve more discriminative features.

**28. [Deep Learning for Patient-Specific Kidney Graft Survival Analysis](https://openalex.org/W2618421739)**

> By learning to jointly predict the time of the event, and its rank in the cox partial log likelihood framework, our deep learning approach outperforms, in terms of survival time prediction quality and concordance index, other common methods for survival analysis, including the Cox Proportional Hazards model and a network trained on the cox partial log-likelihood.
