# What fusion strategies preserve prediction quality under incomplete sensor modalities?

## Findings

“The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.” [W2979637742](https://openalex.org/W2979637742)

“The developed hybrid-fusion approach is capable of stabilizing the classification performance among different participants in terms of reducing accuracy variance of up to 18.1% and increasing minimum, worst-case accuracy up to 16.2%.” [W2979637742](https://openalex.org/W2979637742)

“We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.” [W2940096514](https://openalex.org/W2940096514)

“Moreover, a layer-wise multi-modal fusion strategy effectively exploits the correlations among multiple modalities, where a Mixed Fusion Block (MFB) is proposed to adaptively weight different fusion strategies.” [W3007486523](https://openalex.org/W3007486523)

“Extensive experiments demonstrate the proposed model outperforms other state-of-the-art medical image synthesis methods.” [W3007486523](https://openalex.org/W3007486523)

## Research directions

Compare Adaptive Fusion for RGB-D Salient Object Detection with RGB-D salient object detection, measuring improved salient object detection performance. [W2907643346](https://openalex.org/W2907643346)

Compare Neural Plasticity-Inspired Multimodal Foundation Model for Earth Observation with EO modalities, measuring state-of-the-art performance across multiple downstream tasks. [W4393178589](https://openalex.org/W4393178589)

## Open questions

- What is the impact of sensor fusion on the accuracy of fall detection in wearable devices?
- How does the hybrid-fusion approach in the Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection improve classification performance?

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

**7. [Wearable Camera- and Accelerometer-Based Fall Detection on Portable Devices](https://openalex.org/W2290180986)**

> Moreover, a camera provides an abundance of information, and the results presented here show that fusing camera and accelerometer data not only increases the detection rate, but also decreases the number of false alarms compared to only accelerometer-based or only camera-based systems.

**8. [Wearable Camera- and Accelerometer-Based Fall Detection on Portable Devices](https://openalex.org/W2290180986)**

> Experimental results show that the proposed method outperforms using original HOG and modified HOG, and provides lower false positive rates for the camera-based detection.

**9. [Robust Vision-Based Relative-Localization Approach Using an RGB-Depth Camera and LiDAR Sensor Fusion](https://openalex.org/W2344923532)**

> The 2-D LiDAR data enhance location measurements by replacing results from both visual and depth tracking; through this procedure, multiple LiDAR location measurements for a target are generated.

**10. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> A simple way to solve this problem is to use multiple Kinect sensors in a workspace and combine the measurements from the different sensors.

**11. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> Our contribution is to propose a method to determine the reliability of each tracked 3D position of a joint and then combine multiple observations based on measurement confidence.

**12. [Neural Plasticity-Inspired Multimodal Foundation Model for Earth Observation](https://openalex.org/W4393178589)**

> By continually pretraining on five EO modalities, DOFA achieves state-of-the-art performance across multiple downstream tasks and generalizes well to unseen modalities.

**13. [Neural Plasticity-Inspired Multimodal Foundation Model for Earth Observation](https://openalex.org/W4393178589)**

> Enhanced with hybrid continual pretraining, DOFA+ requires significantly fewer computational resources while outperforming counterparts trained with extensive GPU budgets.

**14. [Hi-Net: Hybrid-Fusion Network for Multi-Modal MR Image Synthesis](https://openalex.org/W3007486523)**

> Moreover, a layer-wise multi-modal fusion strategy effectively exploits the correlations among multiple modalities, where a Mixed Fusion Block (MFB) is proposed to adaptively weight different fusion strategies.

**15. [Hi-Net: Hybrid-Fusion Network for Multi-Modal MR Image Synthesis](https://openalex.org/W3007486523)**

> Extensive experiments demonstrate the proposed model outperforms other state-of-the-art medical image synthesis methods.

**16. [A Robust Vehicle Localization Approach Based on GNSS/IMU/DMI/LiDAR Sensor Fusion for Autonomous Vehicles](https://openalex.org/W2756242387)**

> In order to improve the performance of the fusion of GNSS (Global Navigation Satellite System)/IMU (Inertial Measurement Unit)/DMI (Distance-Measuring Instruments), a multi-constraint fault detection approach is proposed to smooth the vehicle locations in spite of GNSS jumps.

**17. [A Robust Vehicle Localization Approach Based on GNSS/IMU/DMI/LiDAR Sensor Fusion for Autonomous Vehicles](https://openalex.org/W2756242387)**

> Furthermore, the lateral localization error is compensated by the point cloud-based lateral localization method proposed in this paper.

**18. [Adaptive Fusion for RGB-D Salient Object Detection](https://openalex.org/W2907643346)**

> RGB-D (red, green, blue, and depth) salient object detection aims to identify the most visually distinctive objects in a pair of color and depth images.

**19. [Adaptive Fusion for RGB-D Salient Object Detection](https://openalex.org/W2907643346)**

> Based upon an observation that most of the salient objects may stand out at least in one modality, this paper proposes an adaptive fusion scheme to fuse saliency predictions generated from two modalities.
