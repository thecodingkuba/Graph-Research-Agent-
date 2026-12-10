# What fusion strategies preserve prediction quality under incomplete sensor modalities?

## Findings

“However, this method creates a new issue known as the data fusion problem.” [W2332287460](https://openalex.org/W2332287460)

“Our contribution is to propose a method to determine the reliability of each tracked 3D position of a joint and then combine multiple observations based on measurement confidence.” [W2332287460](https://openalex.org/W2332287460)

“The GMU improved the macro f-score performance of single-modality approaches and outperformed other fusion strategies, including mixture of experts models.” [W2587372848](https://openalex.org/W2587372848)

“We propose: i) learning to exploit the latent relationships between multi-channel sensor modalities and specific activities; ii) investigating the effectiveness of data-agnostic augmentation for multi-modal sensor data streams to regularize deep HAR models; and iii) incorporating a classification loss criterion to encourage minimal intra-class representation differences whilst maximising inter-class differences to achieve more discriminative features.” [W3144294392](https://openalex.org/W3144294392)

“Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.” [W4386920567](https://openalex.org/W4386920567)

## Research directions

Compare Gated Multimodal Unit (GMU) model with other fusion strategies, measuring improved macro f-score performance and outperformed other fusion strategies including mixture of experts models. [W2587372848](https://openalex.org/W2587372848)

Compare Attend and Discriminate with state-of-the-art algorithms, measuring learning to exploit the latent relationships between multi-channel sensor modalities and specific activities, and investigating the effects. [W3144294392](https://openalex.org/W3144294392)

## Open questions

- How does the GMU model improve the macro f-score performance compared to other fusion strategies?
- What specific latent relationships between multi-channel sensor modalities and specific activities does the Attend and Discriminate method exploit?

## Source excerpts

**1. [Modal-nexus auto-encoder for multi-modality cellular data integration and imputation](https://openalex.org/W4403519940)**

> Heterogeneous feature spaces and technical noise hinder the cellular data integration and imputation.

**2. [Modal-nexus auto-encoder for multi-modality cellular data integration and imputation](https://openalex.org/W4403519940)**

> The high cost of obtaining matched data across modalities further restricts analysis.

**3. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> However, limited scanning time, image corruption and various imaging protocols often result in incomplete multi-modal images, thus limiting the usage of multi-modal data for clinical purposes.

**4. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> However, this method creates a new issue known as the data fusion problem.

**5. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> Our contribution is to propose a method to determine the reliability of each tracked 3D position of a joint and then combine multiple observations based on measurement confidence.

**6. [Deep Learning for Patient-Specific Kidney Graft Survival Analysis](https://openalex.org/W2618421739)**

> By learning to jointly predict the time of the event, and its rank in the cox partial log likelihood framework, our deep learning approach outperforms, in terms of survival time prediction quality and concordance index, other common methods for survival analysis, including the Cox Proportional Hazards model and a network trained on the cox partial log-likelihood.

**7. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**8. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> By analyzing the accuracy of each sensor on different types of activity, we elaborate custom weights for multimodal sensor fusion that reflect the characteristic of individual activities.

**9. [Stress Detection Using Wearable Physiological and Sociometric Sensors](https://openalex.org/W2368514363)**

> This paper presents a machine learning approach for the automatic detection of stress of people in a social situation by combining two sensor systems that capture physiological and social responses.

**10. [Stress Detection Using Wearable Physiological and Sociometric Sensors](https://openalex.org/W2368514363)**

> Our experimental results show that by combining the measurements from both sensor systems, we could accurately discriminate between stressful and neutral situations during a controlled Trier social stress test (TSST).

**11. [Gated Multimodal Units for Information Fusion](https://openalex.org/W2587372848)**

> The Gated Multimodal Unit (GMU) model is intended to be used as an internal unit in a neural network architecture whose purpose is to find an intermediate representation based on a combination of data from different modalities.

**12. [Gated Multimodal Units for Information Fusion](https://openalex.org/W2587372848)**

> The GMU improved the macro f-score performance of single-modality approaches and outperformed other fusion strategies, including mixture of experts models.

**13. [Attend and Discriminate: Beyond the State-of-the-Art for Human Activity Recognition Using Wearable Sensors](https://openalex.org/W3144294392)**

> We propose: i) learning to exploit the latent relationships between multi-channel sensor modalities and specific activities; ii) investigating the effectiveness of data-agnostic augmentation for multi-modal sensor data streams to regularize deep HAR models; and iii) incorporating a classification loss criterion to encourage minimal intra-class representation differences whilst maximising inter-class differences to achieve more discriminative features.

**14. [VILENS: Visual, Inertial, Lidar, and Leg Odometry for All-Terrain Legged Robots](https://openalex.org/W3178901079)**

> To minimize leg odometry drift, we extend the robot's state with a linear velocity bias term, which is estimated online.

**15. [VILENS: Visual, Inertial, Lidar, and Leg Odometry for All-Terrain Legged Robots](https://openalex.org/W3178901079)**

> This bias is observable because of the tight fusion of this preintegrated velocity factor with vision, lidar, and inertial measurement unit (IMU) factors.

**16. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.

**17. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Secondly, the state-of-the-art algorithms of different multi-sensor fusion algorithms are given.

**18. [R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual Tightly-Coupled State Estimator and Mapping](https://openalex.org/W3181051035)**

> In this letter, we propose a robust, real-time tightly-coupled multi-sensor fusion framework, which fuses measurements from LiDAR, inertial sensor, and visual camera to achieve robust and accurate state estimation.

**19. [Modality-DTA: Multimodality Fusion Strategy for Drug–Target Affinity Prediction](https://openalex.org/W4295298624)**

> We propose Modality-DTA, a novel deep learning method for DTA prediction that leverages the multimodality of drugs and targets.
