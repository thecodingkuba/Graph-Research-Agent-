# How do multimodal models combine measurements when one sensor is unreliable or missing?

## Findings

“Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.” [W4386920567](https://openalex.org/W4386920567)

“Taking advantage of measurements from all individual sensors, our algorithm is robust enough to various visual failure, LiDAR-degenerated scenarios, and is able to run in real time on an on-board computation platform, as shown by extensive experiments conducted in indoor, outdoor, and mixed environments of different scale (see attached video).” [W3181051035](https://openalex.org/W3181051035)

“The feature-level fusion of RGB and inertial sensors provides the overall best performance for the proposed system, with an accuracy rate of 97.6%.” [W2946490545](https://openalex.org/W2946490545)

“To deal with these multiple-location measurements, we propose a modified track-to-track fusion scheme.” [W2344923532](https://openalex.org/W2344923532)

“A novel hybrid fusion scheme is then proposed to combine soft and hard fusion to push the classification performances to approximately 96% accuracy in identifying continuous activities and fall events.” [W2979637742](https://openalex.org/W2979637742)

## Research directions

Compare Introduce a multi-constraint fault detection approach to smooth vehicle locations in spite of GNSS jumps with Original method, measuring Robust performance of the method, robust enough to various visual failure, LiDAR-degenerated scenarios, and able to run in real time on an 0. [W4386920567](https://openalex.org/W4386920567) [W2756242387](https://openalex.org/W2756242387)

Compare Propose a modified track-to-track fusion scheme to deal with multiple-location measurements with Previous track-to-track fusion scheme, measuring Robust localization results, even when one of the trackers fails. [W2946490545](https://openalex.org/W2946490545) [W2344923532](https://openalex.org/W2344923532)

## Open questions

- How does the robustness of the multi-constraint fault detection approach compare to the original method in handling GNSS jumps?
- What is the impact of the modified track-to-track fusion scheme on the accuracy of localization in environments with multiple trackers?

## Source excerpts

**1. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.

**2. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Firstly, a brief introduction of the state estimator formation in SLAM is presented.

**3. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> We show that the gyroscope bias, not accounted for in [1], significantly affects the performance of the method.

**4. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> Compared to the original method, the new approach now models the gyroscope bias and is robust to it.

**5. [Sensor Fusion-Based Low-Cost Vehicle Localization System for Complex Urban Environments](https://openalex.org/W2515303922)**

> The proposed system fuses a global positioning system (GPS), an inertial measurement unit (IMU), a wheel speed sensor, a single front camera, and a digital map via the particle filter.

**6. [A Robust Vehicle Localization Approach Based on GNSS/IMU/DMI/LiDAR Sensor Fusion for Autonomous Vehicles](https://openalex.org/W2756242387)**

> In order to improve the performance of the fusion of GNSS (Global Navigation Satellite System)/IMU (Inertial Measurement Unit)/DMI (Distance-Measuring Instruments), a multi-constraint fault detection approach is proposed to smooth the vehicle locations in spite of GNSS jumps.

**7. [A Robust Vehicle Localization Approach Based on GNSS/IMU/DMI/LiDAR Sensor Fusion for Autonomous Vehicles](https://openalex.org/W2756242387)**

> Furthermore, the lateral localization error is compensated by the point cloud-based lateral localization method proposed in this paper.

**8. [R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual Tightly-Coupled State Estimator and Mapping](https://openalex.org/W3181051035)**

> Taking advantage of measurements from all individual sensors, our algorithm is robust enough to various visual failure, LiDAR-degenerated scenarios, and is able to run in real time on an on-board computation platform, as shown by extensive experiments conducted in indoor, outdoor, and mixed environments of different scale (see attached video).

**9. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> This paper presents a human action recognition system that runs in real time and simultaneously uses a depth camera and an inertial sensor based on a previously developed sensor fusion method.

**10. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> The overall classification rate of the developed real-time system is shown to be >97%, which is at least 9% higher than when each sensing modality is used individually.

**11. [Robust Human Activity Recognition Using Multimodal Feature-Level Fusion](https://openalex.org/W2946490545)**

> The feature-level fusion of RGB and inertial sensors provides the overall best performance for the proposed system, with an accuracy rate of 97.6%.

**12. [Robust Human Activity Recognition Using Multimodal Feature-Level Fusion](https://openalex.org/W2946490545)**

> Due to the complementary trait of the data obtained from the camera and inertial sensors, the utilization of multiple sensing modalities for accurate recognition of human actions is gradually increasing.

**13. [Robust Vision-Based Relative-Localization Approach Using an RGB-Depth Camera and LiDAR Sensor Fusion](https://openalex.org/W2344923532)**

> To deal with these multiple-location measurements, we propose a modified track-to-track fusion scheme.

**14. [Robust Vision-Based Relative-Localization Approach Using an RGB-Depth Camera and LiDAR Sensor Fusion](https://openalex.org/W2344923532)**

> The proposed approach shows robust localization results, even when one of the trackers fails.

**15. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**16. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> A novel hybrid fusion scheme is then proposed to combine soft and hard fusion to push the classification performances to approximately 96% accuracy in identifying continuous activities and fall events.

**17. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> Our approach combats the weaknesses of previous approaches by utilizing additional sensors and exploiting their complementary characteristics.

**18. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> In particular, we use (1) acoustic range information for improved reconstruction and localization, thanks to the reliable distance measurement; (2) depth information from water-pressure sensor for robust initialization, refining the scale, and assisting to limit the drift in the tightly-coupled integration.

**19. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> A simple way to solve this problem is to use multiple Kinect sensors in a workspace and combine the measurements from the different sensors.

**20. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> In this research, we developed a human skeleton tracking system using the Kalman filter framework, in which multiple Kinect sensors are used to correct inaccurate tracking data from a single Kinect sensor.

**21. [From Data Acquisition to Data Fusion: A Comprehensive Review and a Roadmap for the Identification of Activities of Daily Living Using Mobile Devices](https://openalex.org/W2258703375)**

> Sensor data fusion techniques are used to consolidate the data collected from several sensors, increasing the reliability of the algorithms for the identification of the different activities.

**22. [From Data Acquisition to Data Fusion: A Comprehensive Review and a Roadmap for the Identification of Activities of Daily Living Using Mobile Devices](https://openalex.org/W2258703375)**

> The main purpose of this paper is to present an overview of the state of the art to identify examples of sensor data fusion techniques that can be applied to the sensors available in mobile devices aiming to identify activities of daily living (ADLs).

**23. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We develop a Long Short-Term Memory (LSTM) network framework to support training of a deep learning model on human activity data, which is acquired in both real-world and controlled environments.

**24. [A Survey of Visual SLAM in Dynamic Environment: The Evolution From Geometric to Semantic Approaches](https://openalex.org/W4400111956)**

> This survey presents a comprehensive analysis of visual SLAM in dynamic settings, an area significantly advanced by semantic understanding and sensor fusion technologies.

**25. [A Review of Multi-Sensor Fusion SLAM Systems Based on 3D LIDAR](https://openalex.org/W4282830511)**

> In recent years, a large number of LIDAR-based multi-sensor fusion SLAM works have emerged in order to obtain a more stable and robust system.
