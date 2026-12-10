# How do multimodal models combine measurements when one sensor is unreliable or missing?

## Findings

“We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.” [W2940096514](https://openalex.org/W2940096514)

“Taking advantage of measurements from all individual sensors, our algorithm is robust enough to various visual failure, LiDAR-degenerated scenarios, and is able to run in real time on an on-board computation platform, as shown by extensive experiments conducted in indoor, outdoor, and mixed environments of different scale (see attached video).” [W3181051035](https://openalex.org/W3181051035)

“Then we analyze the deficiencies associated with the reviewed approaches and formulate some future research considerations.” [W4386920567](https://openalex.org/W4386920567)

“To deal with these multiple-location measurements, we propose a modified track-to-track fusion scheme.” [W2344923532](https://openalex.org/W2344923532)

“Existing accelerometer-based human activity recognition (HAR) benchmark datasets that were recorded during free living suffer from non-fixed sensor placement, the usage of only one sensor, and unreliable annotations.” [W3214868319](https://openalex.org/W3214868319)

## Research directions

Compare a modified track-to-track fusion scheme with original method, measuring robust localization results, even when one of the trackers fails. [W2344923532](https://openalex.org/W2344923532)

Compare a human skeleton tracking system using the Kalman filter framework with single Kinect sensor, measuring correct inaccurate tracking data from a single Kinect sensor. [W3214868319](https://openalex.org/W3214868319)

## Open questions

- What are the specific challenges in the effective fusion of multimodal data, especially when data heterogeneity exists?
- How can we improve the robustness of multimodal sensor fusion in scenarios where one sensor is unreliable or missing?

## Source excerpts

**1. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**2. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> By analyzing the accuracy of each sensor on different types of activity, we elaborate custom weights for multimodal sensor fusion that reflect the characteristic of individual activities.

**3. [Sensor Fusion-Based Low-Cost Vehicle Localization System for Complex Urban Environments](https://openalex.org/W2515303922)**

> The proposed system fuses a global positioning system (GPS), an inertial measurement unit (IMU), a wheel speed sensor, a single front camera, and a digital map via the particle filter.

**4. [R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual Tightly-Coupled State Estimator and Mapping](https://openalex.org/W3181051035)**

> Taking advantage of measurements from all individual sensors, our algorithm is robust enough to various visual failure, LiDAR-degenerated scenarios, and is able to run in real time on an on-board computation platform, as shown by extensive experiments conducted in indoor, outdoor, and mixed environments of different scale (see attached video).

**5. [R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual Tightly-Coupled State Estimator and Mapping](https://openalex.org/W3181051035)**

> Moreover, the results show that our proposed framework can improve the accuracy of state-of-the-art LiDAR-inertial or visual-inertial odometry.

**6. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Secondly, the state-of-the-art algorithms of different multi-sensor fusion algorithms are given.

**7. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Then we analyze the deficiencies associated with the reviewed approaches and formulate some future research considerations.

**8. [A Robust Vehicle Localization Approach Based on GNSS/IMU/DMI/LiDAR Sensor Fusion for Autonomous Vehicles](https://openalex.org/W2756242387)**

> In order to improve the performance of the fusion of GNSS (Global Navigation Satellite System)/IMU (Inertial Measurement Unit)/DMI (Distance-Measuring Instruments), a multi-constraint fault detection approach is proposed to smooth the vehicle locations in spite of GNSS jumps.

**9. [A Robust Vehicle Localization Approach Based on GNSS/IMU/DMI/LiDAR Sensor Fusion for Autonomous Vehicles](https://openalex.org/W2756242387)**

> Furthermore, the lateral localization error is compensated by the point cloud-based lateral localization method proposed in this paper.

**10. [LIV-GaussMap: LiDAR-Inertial-Visual Fusion for Real-Time 3D Radiance Field Map Rendering](https://openalex.org/W4396853098)**

> This system leverages the complementary characteristics of LiDAR and visual data to capture the geometric structures of large-scale 3D scenes and restore their visual surface information with high fidelity.

**11. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> Our approach combats the weaknesses of previous approaches by utilizing additional sensors and exploiting their complementary characteristics.

**12. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> In particular, we use (1) acoustic range information for improved reconstruction and localization, thanks to the reliable distance measurement; (2) depth information from water-pressure sensor for robust initialization, refining the scale, and assisting to limit the drift in the tightly-coupled integration.

**13. [k-POD: A Method fork-Means Clustering of Missing Data](https://openalex.org/W2191264216)**

> Mainstream approaches to clustering missing data reduce the missing data problem to a complete data formulation through either deletion or imputation but these solutions may incur significant costs.

**14. [A combined approach for single-cell mRNA and intracellular protein expression analysis](https://openalex.org/W3164706810)**

> SPARC presents a state-of-the-art co-profiling method that overcomes current limitations in throughput and protein localization, including removing the need for cell fixation.

**15. [A combined approach for single-cell mRNA and intracellular protein expression analysis](https://openalex.org/W3164706810)**

> Combined measurements of mRNA and protein expression in single cells enable in-depth analysis of cellular states.

**16. [Robust Vision-Based Relative-Localization Approach Using an RGB-Depth Camera and LiDAR Sensor Fusion](https://openalex.org/W2344923532)**

> To deal with these multiple-location measurements, we propose a modified track-to-track fusion scheme.

**17. [Robust Vision-Based Relative-Localization Approach Using an RGB-Depth Camera and LiDAR Sensor Fusion](https://openalex.org/W2344923532)**

> The proposed approach shows robust localization results, even when one of the trackers fails.

**18. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> Compared to the original method, the new approach now models the gyroscope bias and is robust to it.

**19. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> We show that the gyroscope bias, not accounted for in [1], significantly affects the performance of the method.

**20. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**21. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> A simple way to solve this problem is to use multiple Kinect sensors in a workspace and combine the measurements from the different sensors.

**22. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> In this research, we developed a human skeleton tracking system using the Kalman filter framework, in which multiple Kinect sensors are used to correct inaccurate tracking data from a single Kinect sensor.

**23. [HARTH: A Human Activity Recognition Dataset for Machine Learning](https://openalex.org/W3214868319)**

> Existing accelerometer-based human activity recognition (HAR) benchmark datasets that were recorded during free living suffer from non-fixed sensor placement, the usage of only one sensor, and unreliable annotations.

**24. [Asynchronous Trajectory Matching-Based Multimodal Maritime Data Fusion for Vessel Traffic Surveillance in Inland Waterways](https://openalex.org/W4381732906)**

> However, the performance of AIS and video data fusion is susceptible to issues such as data spatial difference, message asynchronous transmission, visual object occlusion, etc.

**25. [Asynchronous Trajectory Matching-Based Multimodal Maritime Data Fusion for Vessel Traffic Surveillance in Inland Waterways](https://openalex.org/W4381732906)**

> In addition, by combining the AIS-and video-based movement features, we also present a prior knowledge-driven anti-occlusion method to yield accurate and robust vessel tracking results under occlusion conditions.

**26. [FL-FD: Federated learning-based fall detection with multimodal data fusion](https://openalex.org/W4381850046)**

> Yet, data heterogeneity between sources has posed a challenge for the effective fusion of such data.

**27. [FL-FD: Federated learning-based fall detection with multimodal data fusion](https://openalex.org/W4381850046)**

> The proposed method is evaluated using the UP-Fall dataset, where we perform different fall detection tasks: binary classification for fall and non-fall detection yields a remarkable accuracy of 99.927%, while multi-classification for different fall activity recognition attains an accurate result of 89.769%.
