# How do multimodal models combine measurements when one sensor is unreliable or missing?

## Findings

“The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.” [W2979637742](https://openalex.org/W2979637742)

“A novel hybrid fusion scheme is then proposed to combine soft and hard fusion to push the classification performances to approximately 96% accuracy in identifying continuous activities and fall events.” [W2979637742](https://openalex.org/W2979637742)

“We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.” [W2940096514](https://openalex.org/W2940096514)

“Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.” [W4386920567](https://openalex.org/W4386920567)

“Firstly, a brief introduction of the state estimator formation in SLAM is presented.” [W4386920567](https://openalex.org/W4386920567)

## Research directions

Compare sensor fusion with stand-alone sensor, measuring improved classification performance. [W2979637742](https://openalex.org/W2979637742) [W2940096514](https://openalex.org/W2940096514)

Compare multi-sensor fusion with single sensor, measuring robustness to sensor failures. [W4386920567](https://openalex.org/W4386920567)

## Open questions

- How does sensor fusion improve the robustness of multimodal models in the presence of unreliable or missing data?
- What are the specific advantages of using a two-level ensemble model for multimodal sensor fusion in human activity recognition?

## Source excerpts

**1. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**2. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> A novel hybrid fusion scheme is then proposed to combine soft and hard fusion to push the classification performances to approximately 96% accuracy in identifying continuous activities and fall events.

**3. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> This paper presents a human action recognition system that runs in real time and simultaneously uses a depth camera and an inertial sensor based on a previously developed sensor fusion method.

**4. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> A decision-level fusion is then performed.

**5. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**6. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.

**7. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Firstly, a brief introduction of the state estimator formation in SLAM is presented.

**8. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> Our approach combats the weaknesses of previous approaches by utilizing additional sensors and exploiting their complementary characteristics.

**9. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> In particular, we use (1) acoustic range information for improved reconstruction and localization, thanks to the reliable distance measurement; (2) depth information from water-pressure sensor for robust initialization, refining the scale, and assisting to limit the drift in the tightly-coupled integration.

**10. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> Compared to the original method, the new approach now models the gyroscope bias and is robust to it.

**11. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> We show that the gyroscope bias, not accounted for in [1], significantly affects the performance of the method.

**12. [Robust Vision-Based Relative-Localization Approach Using an RGB-Depth Camera and LiDAR Sensor Fusion](https://openalex.org/W2344923532)**

> With the proposed approach, a target's three-dimensional (3-D) and 2-D position information is measured with an RGB-D camera and LiDAR sensor, respectively, to find the location of a target by incorporating visual-tracking algorithms, depth information of the structured light sensor, and a low-level vision-LiDAR fusion algorithm, e.g., extrinsic calibration.

**13. [Robust Vision-Based Relative-Localization Approach Using an RGB-Depth Camera and LiDAR Sensor Fusion](https://openalex.org/W2344923532)**

> The 2-D LiDAR data enhance location measurements by replacing results from both visual and depth tracking; through this procedure, multiple LiDAR location measurements for a target are generated.

**14. [Sensor Fusion-Based Low-Cost Vehicle Localization System for Complex Urban Environments](https://openalex.org/W2515303922)**

> The proposed system fuses a global positioning system (GPS), an inertial measurement unit (IMU), a wheel speed sensor, a single front camera, and a digital map via the particle filter.

**15. [Sensor Fusion-Based Low-Cost Vehicle Localization System for Complex Urban Environments](https://openalex.org/W2515303922)**

> Fourth, it requests the perception sensor module to transmit a small amount of information to the vehicle localization module.

**16. [R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual Tightly-Coupled State Estimator and Mapping](https://openalex.org/W3181051035)**

> Taking advantage of measurements from all individual sensors, our algorithm is robust enough to various visual failure, LiDAR-degenerated scenarios, and is able to run in real time on an on-board computation platform, as shown by extensive experiments conducted in indoor, outdoor, and mixed environments of different scale (see attached video).

**17. [R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual Tightly-Coupled State Estimator and Mapping](https://openalex.org/W3181051035)**

> Our proposed framework is composed of two parts: the filter-based odometry and factor graph optimization.

**18. [Asynchronous Trajectory Matching-Based Multimodal Maritime Data Fusion for Vessel Traffic Surveillance in Inland Waterways](https://openalex.org/W4381732906)**

> However, the performance of AIS and video data fusion is susceptible to issues such as data spatial difference, message asynchronous transmission, visual object occlusion, etc.

**19. [A Robust Vehicle Localization Approach Based on GNSS/IMU/DMI/LiDAR Sensor Fusion for Autonomous Vehicles](https://openalex.org/W2756242387)**

> In order to improve the performance of the fusion of GNSS (Global Navigation Satellite System)/IMU (Inertial Measurement Unit)/DMI (Distance-Measuring Instruments), a multi-constraint fault detection approach is proposed to smooth the vehicle locations in spite of GNSS jumps.

**20. [A Robust Vehicle Localization Approach Based on GNSS/IMU/DMI/LiDAR Sensor Fusion for Autonomous Vehicles](https://openalex.org/W2756242387)**

> Furthermore, the lateral localization error is compensated by the point cloud-based lateral localization method proposed in this paper.

**21. [A combined approach for single-cell mRNA and intracellular protein expression analysis](https://openalex.org/W3164706810)**

> SPARC presents a state-of-the-art co-profiling method that overcomes current limitations in throughput and protein localization, including removing the need for cell fixation.

**22. [A combined approach for single-cell mRNA and intracellular protein expression analysis](https://openalex.org/W3164706810)**

> Combined measurements of mRNA and protein expression in single cells enable in-depth analysis of cellular states.

**23. [A Latent Factor Analysis-Based Approach to Online Sparse Streaming Feature Selection](https://openalex.org/W3193978175)**

> However, this assumption does not always hold in many real applications.

**24. [A Latent Factor Analysis-Based Approach to Online Sparse Streaming Feature Selection](https://openalex.org/W3193978175)**

> Its main idea is to apply latent factor analysis to pre-estimate missing data in sparse streaming features before conducting feature selection, thereby addressing the missing data issue effectively and efficiently.
