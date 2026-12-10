# How do multimodal models combine measurements when one sensor is unreliable or missing?

## Findings

“Based on the recent success of recurrent neural networks for time series domains, we propose a generic deep framework for activity recognition based on convolutional and LSTM recurrent units, which: (i) is suitable for multimodal wearable sensors; (ii) can perform sensor fusion naturally; (iii) does not require expert knowledge in designing features; and (iv) explicitly models the temporal dynamics of feature activations.” [W2270470215](https://openalex.org/W2270470215)

“Our results show that the framework can be applied to homogeneous sensor modalities, but can also fuse multimodal sensors to improve performance.” [W2270470215](https://openalex.org/W2270470215)

“We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.” [W2940096514](https://openalex.org/W2940096514)

“By analyzing the accuracy of each sensor on different types of activity, we elaborate custom weights for multimodal sensor fusion that reflect the characteristic of individual activities.” [W2940096514](https://openalex.org/W2940096514)

“Taking advantage of measurements from all individual sensors, our algorithm is robust enough to various visual failure, LiDAR-degenerated scenarios, and is able to run in real time on an on-board computation platform, as shown by extensive experiments conducted in indoor, outdoor, and mixed environments of different scale (see attached video).” [W3181051035](https://openalex.org/W3181051035)

## Research directions

Compare custom weights for multimodal sensor fusion with standard sensor fusion techniques, measuring improved classification performance and activity recognition accuracy. [W2940096514](https://openalex.org/W2940096514)

Compare soft feature fusion between wearable sensors and radar data with hard-fusion methods, measuring enhanced recognition and detection of human activities. [W2979637742](https://openalex.org/W2979637742) [W2246021102](https://openalex.org/W2246021102)

## Open questions

- How do the custom weights affect the performance of multimodal sensor fusion in activity recognition?
- What is the impact of using different types of sensors (e.g., visual, LiDAR, IMU) on the robustness of the fusion algorithms?

## Source excerpts

**1. [Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition](https://openalex.org/W2270470215)**

> Based on the recent success of recurrent neural networks for time series domains, we propose a generic deep framework for activity recognition based on convolutional and LSTM recurrent units, which: (i) is suitable for multimodal wearable sensors; (ii) can perform sensor fusion naturally; (iii) does not require expert knowledge in designing features; and (iv) explicitly models the temporal dynamics of feature activations.

**2. [Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition](https://openalex.org/W2270470215)**

> Our results show that the framework can be applied to homogeneous sensor modalities, but can also fuse multimodal sensors to improve performance.

**3. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.

**4. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Firstly, a brief introduction of the state estimator formation in SLAM is presented.

**5. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**6. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> By analyzing the accuracy of each sensor on different types of activity, we elaborate custom weights for multimodal sensor fusion that reflect the characteristic of individual activities.

**7. [R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual Tightly-Coupled State Estimator and Mapping](https://openalex.org/W3181051035)**

> Taking advantage of measurements from all individual sensors, our algorithm is robust enough to various visual failure, LiDAR-degenerated scenarios, and is able to run in real time on an on-board computation platform, as shown by extensive experiments conducted in indoor, outdoor, and mixed environments of different scale (see attached video).

**8. [LIV-GaussMap: LiDAR-Inertial-Visual Fusion for Real-Time 3D Radiance Field Map Rendering](https://openalex.org/W4396853098)**

> This system leverages the complementary characteristics of LiDAR and visual data to capture the geometric structures of large-scale 3D scenes and restore their visual surface information with high fidelity.

**9. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> Our approach combats the weaknesses of previous approaches by utilizing additional sensors and exploiting their complementary characteristics.

**10. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> In particular, we use (1) acoustic range information for improved reconstruction and localization, thanks to the reliable distance measurement; (2) depth information from water-pressure sensor for robust initialization, refining the scale, and assisting to limit the drift in the tightly-coupled integration.

**11. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**12. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> The developed real-time system is evaluated using a publicly available multimodal human action recognition data set by considering a comprehensive set of human actions.

**13. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> Compared to the original method, the new approach now models the gyroscope bias and is robust to it.

**14. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> We show that the gyroscope bias, not accounted for in [1], significantly affects the performance of the method.

**15. [A Review of Multi-Sensor Fusion SLAM Systems Based on 3D LIDAR](https://openalex.org/W4282830511)**

> In recent years, a large number of LIDAR-based multi-sensor fusion SLAM works have emerged in order to obtain a more stable and robust system.

**16. [A Review of Multi-Sensor Fusion SLAM Systems Based on 3D LIDAR](https://openalex.org/W4282830511)**

> After summarizing the basic idea of SLAM and the necessity of multi-sensor fusion, this paper introduces the basic principles and recent work of multi-sensor fusion in detail from four aspects based on the types of fused sensors and data coupling methods.

**17. [Sensor Fusion-Based Low-Cost Vehicle Localization System for Complex Urban Environments](https://openalex.org/W2515303922)**

> The proposed system fuses a global positioning system (GPS), an inertial measurement unit (IMU), a wheel speed sensor, a single front camera, and a digital map via the particle filter.

**18. [Sensor Fusion-Based Low-Cost Vehicle Localization System for Complex Urban Environments](https://openalex.org/W2515303922)**

> Fourth, it requests the perception sensor module to transmit a small amount of information to the vehicle localization module.

**19. [A Robust Vehicle Localization Approach Based on GNSS/IMU/DMI/LiDAR Sensor Fusion for Autonomous Vehicles](https://openalex.org/W2756242387)**

> In order to improve the performance of the fusion of GNSS (Global Navigation Satellite System)/IMU (Inertial Measurement Unit)/DMI (Distance-Measuring Instruments), a multi-constraint fault detection approach is proposed to smooth the vehicle locations in spite of GNSS jumps.

**20. [A Robust Vehicle Localization Approach Based on GNSS/IMU/DMI/LiDAR Sensor Fusion for Autonomous Vehicles](https://openalex.org/W2756242387)**

> Furthermore, the lateral localization error is compensated by the point cloud-based lateral localization method proposed in this paper.

**21. [Asynchronous Trajectory Matching-Based Multimodal Maritime Data Fusion for Vessel Traffic Surveillance in Inland Waterways](https://openalex.org/W4381732906)**

> To further improve vessel traffic surveillance, it becomes necessary to fuse the AIS and video data to simultaneously capture the visual features, identity, and dynamic information for the vessels of interest.

**22. [Asynchronous Trajectory Matching-Based Multimodal Maritime Data Fusion for Vessel Traffic Surveillance in Inland Waterways](https://openalex.org/W4381732906)**

> The experimental results have demonstrated that our method is capable of guaranteeing high-reliable data fusion and anti-occlusion vessel tracking.

**23. [From Data Acquisition to Data Fusion: A Comprehensive Review and a Roadmap for the Identification of Activities of Daily Living Using Mobile Devices](https://openalex.org/W2258703375)**

> Sensor data fusion techniques are used to consolidate the data collected from several sensors, increasing the reliability of the algorithms for the identification of the different activities.

**24. [From Data Acquisition to Data Fusion: A Comprehensive Review and a Roadmap for the Identification of Activities of Daily Living Using Mobile Devices](https://openalex.org/W2258703375)**

> The main purpose of this paper is to present an overview of the state of the art to identify examples of sensor data fusion techniques that can be applied to the sensors available in mobile devices aiming to identify activities of daily living (ADLs).

**25. [Robust Vision-Based Relative-Localization Approach Using an RGB-Depth Camera and LiDAR Sensor Fusion](https://openalex.org/W2344923532)**

> With the proposed approach, a target's three-dimensional (3-D) and 2-D position information is measured with an RGB-D camera and LiDAR sensor, respectively, to find the location of a target by incorporating visual-tracking algorithms, depth information of the structured light sensor, and a low-level vision-LiDAR fusion algorithm, e.g., extrinsic calibration.

**26. [Robust Vision-Based Relative-Localization Approach Using an RGB-Depth Camera and LiDAR Sensor Fusion](https://openalex.org/W2344923532)**

> The 2-D LiDAR data enhance location measurements by replacing results from both visual and depth tracking; through this procedure, multiple LiDAR location measurements for a target are generated.

**27. [HARTH: A Human Activity Recognition Dataset for Machine Learning](https://openalex.org/W3214868319)**

> Existing accelerometer-based human activity recognition (HAR) benchmark datasets that were recorded during free living suffer from non-fixed sensor placement, the usage of only one sensor, and unreliable annotations.

**28. [HARTH: A Human Activity Recognition Dataset for Machine Learning](https://openalex.org/W3214868319)**

> Experts annotated the data independently using the camera's video signal and achieved high inter-rater agreement (Fleiss' Kappa =0.96).
