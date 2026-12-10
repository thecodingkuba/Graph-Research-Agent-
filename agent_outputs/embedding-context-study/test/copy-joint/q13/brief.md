# What fusion strategies preserve prediction quality under incomplete sensor modalities?

## Findings

“The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.” [W2979637742](https://openalex.org/W2979637742)

“The developed hybrid-fusion approach is capable of stabilizing the classification performance among different participants in terms of reducing accuracy variance of up to 18.1% and increasing minimum, worst-case accuracy up to 16.2%.” [W2979637742](https://openalex.org/W2979637742)

“We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.” [W2940096514](https://openalex.org/W2940096514)

“Moreover, a layer-wise multi-modal fusion strategy effectively exploits the correlations among multiple modalities, where a Mixed Fusion Block (MFB) is proposed to adaptively weight different fusion strategies.” [W3007486523](https://openalex.org/W3007486523)

“Extensive experiments demonstrate the proposed model outperforms other state-of-the-art medical image synthesis methods.” [W3007486523](https://openalex.org/W3007486523)

## Research directions

Compare Two-level ensemble model with Individual use of each sensing modality, measuring Overall classification rate of >97% (at least 9% higher than when each sensing modality is used individually). [W2246021102](https://openalex.org/W2246021102) [W2898242330](https://openalex.org/W2898242330)

Compare Layer-wise multi-modal fusion strategy with Individual use of each sensor modality, measuring Extensive experiments demonstrate the proposed model outperforms other state-of-the-art medical image synthesis methods. [W3007486523](https://openalex.org/W3007486523) [W2246021102](https://openalex.org/W2246021102)

## Open questions

- What are the specific correlations among multiple modalities that the proposed layer-wise multi-modal fusion strategy exploits?
- How does the two-level ensemble model improve the classification performance compared to using individual sensor modalities?

## Source excerpts

**1. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**2. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The developed hybrid-fusion approach is capable of stabilizing the classification performance among different participants in terms of reducing accuracy variance of up to 18.1% and increasing minimum, worst-case accuracy up to 16.2%.

**3. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> The developed real-time system is evaluated using a publicly available multimodal human action recognition data set by considering a comprehensive set of human actions.

**4. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> The overall classification rate of the developed real-time system is shown to be >97%, which is at least 9% higher than when each sensing modality is used individually.

**5. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We develop a Long Short-Term Memory (LSTM) network framework to support training of a deep learning model on human activity data, which is acquired in both real-world and controlled environments.

**6. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**7. [Hi-Net: Hybrid-Fusion Network for Multi-Modal MR Image Synthesis](https://openalex.org/W3007486523)**

> Moreover, a layer-wise multi-modal fusion strategy effectively exploits the correlations among multiple modalities, where a Mixed Fusion Block (MFB) is proposed to adaptively weight different fusion strategies.

**8. [Hi-Net: Hybrid-Fusion Network for Multi-Modal MR Image Synthesis](https://openalex.org/W3007486523)**

> Extensive experiments demonstrate the proposed model outperforms other state-of-the-art medical image synthesis methods.

**9. [Deep learning analysis of mobile physiological, environmental and location sensor data for emotion detection](https://openalex.org/W2898242330)**

> Our approach employs a series of learning algorithms including a hybrid approach using Convolutional Neural Network and Long Short-term Memory Recurrent Neural Network (CNN-LSTM) on the raw sensor data, eliminating the needs for manual feature extraction and engineering.

**10. [Deep learning analysis of mobile physiological, environmental and location sensor data for emotion detection](https://openalex.org/W2898242330)**

> The results show that the adoption of deep-learning approaches is effective in human emotion classification when large number of sensors input is utilised (average accuracy 95% and F-Measure=%95) and the hybrid models outperform traditional fully connected deep neural network (average accuracy 73% and F-Measure=73%).

**11. [SelfVIO: Self-supervised deep monocular Visual–Inertial Odometry and depth estimation](https://openalex.org/W2990791152)**

> To overcome the data limitation, self-supervised learning has emerged as a promising alternative that exploits constraints such as geometric and photometric consistency in the scene.

**12. [VPFNet: Improving 3D Object Detection With Virtual Point Based LiDAR and Stereo Data Fusion](https://openalex.org/W3216015562)**

> In this paper, we presentVPFNet—a new architecture that cleverly aligns and aggregates the point cloud and image data at the “virtual” points.

**13. [VPFNet: Improving 3D Object Detection With Virtual Point Based LiDAR and Stereo Data Fusion](https://openalex.org/W3216015562)**

> Particularly, with their density lying between that of the 3D points and 2D pixels, the virtual points can nicely bridge the resolution gap between the two sensors, and thus preserve more information for processing.

**14. [Sensor Fusion-Based Low-Cost Vehicle Localization System for Complex Urban Environments](https://openalex.org/W2515303922)**

> The proposed system fuses a global positioning system (GPS), an inertial measurement unit (IMU), a wheel speed sensor, a single front camera, and a digital map via the particle filter.

**15. [Sensor Fusion-Based Low-Cost Vehicle Localization System for Complex Urban Environments](https://openalex.org/W2515303922)**

> Fourth, it requests the perception sensor module to transmit a small amount of information to the vehicle localization module.

**16. [A Robust Vehicle Localization Approach Based on GNSS/IMU/DMI/LiDAR Sensor Fusion for Autonomous Vehicles](https://openalex.org/W2756242387)**

> In order to improve the performance of the fusion of GNSS (Global Navigation Satellite System)/IMU (Inertial Measurement Unit)/DMI (Distance-Measuring Instruments), a multi-constraint fault detection approach is proposed to smooth the vehicle locations in spite of GNSS jumps.

**17. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> To address this issue, in this paper, we propose a novel unified multi-modal image synthesis method for missing modality imputation.

**18. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> To this end, we specifically design a Commonality- and Discrepancy-Sensitive Encoder for the generator to exploit both modality-invariant and specific information contained in input modalities.
