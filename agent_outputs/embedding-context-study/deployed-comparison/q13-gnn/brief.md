# What fusion strategies preserve prediction quality under incomplete sensor modalities?

## Findings

“While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.” [W4289550913](https://openalex.org/W4289550913)

“For the model-based fusion scheme, we use a spatiotemporal graph convolution network for the skeleton modality to learn attention weights that will be transferred to the network of the RGB modality.” [W4282943820](https://openalex.org/W4282943820)

“Upon aggregating the results of multiple modalities, our method is found to outperform state-of-the-art approaches on six evaluation protocols of the five datasets; thus, the proposed MMNet can effectively capture mutually complementary features in different RGB-D video modalities and provide more discriminative features for HAR.” [W4282943820](https://openalex.org/W4282943820)

“Sensor data fusion techniques are used to consolidate the data collected from several sensors, increasing the reliability of the algorithms for the identification of the different activities.” [W2258703375](https://openalex.org/W2258703375)

“We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.” [W2940096514](https://openalex.org/W2940096514)

## Research directions

Compare soft and hard fusion with traditional fully connected deep neural network, measuring higher classification performances in identifying continuous activities and fall events. [W2979637742](https://openalex.org/W2979637742) [W4282943820](https://openalex.org/W4282943820)

Compare sensor data fusion techniques with feature engineering, measuring overall best performance for the proposed system. [W2258703375](https://openalex.org/W2258703375)

## Open questions

- What is the impact of sensor data fusion on the accuracy of human activity recognition in real-time?
- How does the combination of different sensor modalities affect the robustness of the system in varying environmental conditions?

## Source excerpts

**1. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.

**2. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> We evaluate the effectiveness of COCOA against eight recently introduced state-of-the-art self-supervised models, and two supervised baselines across five public datasets.

**3. [Attend and Discriminate: Beyond the State-of-the-Art for Human Activity Recognition Using Wearable Sensors](https://openalex.org/W3144294392)**

> We propose: i) learning to exploit the latent relationships between multi-channel sensor modalities and specific activities; ii) investigating the effectiveness of data-agnostic augmentation for multi-modal sensor data streams to regularize deep HAR models; and iii) incorporating a classification loss criterion to encourage minimal intra-class representation differences whilst maximising inter-class differences to achieve more discriminative features.

**4. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**5. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> A novel hybrid fusion scheme is then proposed to combine soft and hard fusion to push the classification performances to approximately 96% accuracy in identifying continuous activities and fall events.

**6. [Human activity recognition using multisensor data fusion based on Reservoir Computing](https://openalex.org/W2311161367)**

> In this work, we present an activity recognition system that classifies in the near real-time a set of common daily activities exploiting both the data sampled by sensors embedded in a smartphone carried out by the user and the reciprocal Received Signal Strength (RSS) values coming from worn wireless sensor devices and from sensors deployed in the environment.

**7. [Channel-Equalization-HAR: A Light-weight Convolutional Neural Network for Wearable Sensor Based Human Activity Recognition](https://openalex.org/W4285248638)**

> In this paper, we provide an alternative called Channel Equalization to reactivate these inhibited channels by performing whitening or decorrelation operation, which compels all channels to contribute more or less to feature representation.

**8. [Channel-Equalization-HAR: A Light-weight Convolutional Neural Network for Wearable Sensor Based Human Activity Recognition](https://openalex.org/W4285248638)**

> To our knowledge, the Channel Equalization is for the first time to be applied in multimodal HAR scenario.

**9. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> A decision-level fusion is then performed.

**10. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> This paper presents a human action recognition system that runs in real time and simultaneously uses a depth camera and an inertial sensor based on a previously developed sensor fusion method.

**11. [MMNet: A Model-Based Multimodal Network for Human Action Recognition in RGB-D Videos](https://openalex.org/W4282943820)**

> For the model-based fusion scheme, we use a spatiotemporal graph convolution network for the skeleton modality to learn attention weights that will be transferred to the network of the RGB modality.

**12. [MMNet: A Model-Based Multimodal Network for Human Action Recognition in RGB-D Videos](https://openalex.org/W4282943820)**

> Upon aggregating the results of multiple modalities, our method is found to outperform state-of-the-art approaches on six evaluation protocols of the five datasets; thus, the proposed MMNet can effectively capture mutually complementary features in different RGB-D video modalities and provide more discriminative features for HAR.

**13. [Deep learning analysis of mobile physiological, environmental and location sensor data for emotion detection](https://openalex.org/W2898242330)**

> The results show that the adoption of deep-learning approaches is effective in human emotion classification when large number of sensors input is utilised (average accuracy 95% and F-Measure=%95) and the hybrid models outperform traditional fully connected deep neural network (average accuracy 73% and F-Measure=73%).

**14. [Deep learning analysis of mobile physiological, environmental and location sensor data for emotion detection](https://openalex.org/W2898242330)**

> Furthermore, the hybrid models outperform previously developed Ensemble algorithms that utilise feature engineering to train the model average accuracy 83% and F-Measure=82%)

**15. [From Data Acquisition to Data Fusion: A Comprehensive Review and a Roadmap for the Identification of Activities of Daily Living Using Mobile Devices](https://openalex.org/W2258703375)**

> Sensor data fusion techniques are used to consolidate the data collected from several sensors, increasing the reliability of the algorithms for the identification of the different activities.

**16. [From Data Acquisition to Data Fusion: A Comprehensive Review and a Roadmap for the Identification of Activities of Daily Living Using Mobile Devices](https://openalex.org/W2258703375)**

> However, mobile devices have several constraints, e.g., low memory, low battery life and low processing power, and some data fusion techniques are not suited to this scenario.

**17. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> To address this issue, in this paper, we propose a novel unified multi-modal image synthesis method for missing modality imputation.

**18. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> The module performs both hard integration and soft integration, ensuring the effectiveness of feature combination while avoiding information loss.

**19. [Robust Human Activity Recognition Using Multimodal Feature-Level Fusion](https://openalex.org/W2946490545)**

> The feature-level fusion of RGB and inertial sensors provides the overall best performance for the proposed system, with an accuracy rate of 97.6%.

**20. [Wearable Camera- and Accelerometer-Based Fall Detection on Portable Devices](https://openalex.org/W2290180986)**

> Moreover, a camera provides an abundance of information, and the results presented here show that fusing camera and accelerometer data not only increases the detection rate, but also decreases the number of false alarms compared to only accelerometer-based or only camera-based systems.

**21. [Wearable Camera- and Accelerometer-Based Fall Detection on Portable Devices](https://openalex.org/W2290180986)**

> Experimental results show that the proposed method outperforms using original HOG and modified HOG, and provides lower false positive rates for the camera-based detection.

**22. [Human Activity Classification in Smartphones Using Accelerometer and Gyroscope Sensors](https://openalex.org/W2774090517)**

> Feature and score level fusion are explored for information fusion.

**23. [Stress Detection Using Wearable Physiological and Sociometric Sensors](https://openalex.org/W2368514363)**

> Our experimental results show that by combining the measurements from both sensor systems, we could accurately discriminate between stressful and neutral situations during a controlled Trier social stress test (TSST).

**24. [Stress Detection Using Wearable Physiological and Sociometric Sensors](https://openalex.org/W2368514363)**

> Moreover, this paper assesses the discriminative ability of each sensor modality individually and considers their suitability for real-time stress detection.

**25. [A Novel Visible-Depth-Thermal Image Dataset of Salient Object Detection for Robotic Visual Perception](https://openalex.org/W4313008766)**

> Multiple modal images will be introduced to assist each other to highlight the salient regions.

**26. [A Novel Visible-Depth-Thermal Image Dataset of Salient Object Detection for Robotic Visual Perception](https://openalex.org/W4313008766)**

> In order to achieve effective cross-modal feature fusion while suppressing information interference, a hierarchical weighted suppress interference (HWSI) method is proposed.

**27. [Hi-Net: Hybrid-Fusion Network for Multi-Modal MR Image Synthesis](https://openalex.org/W3007486523)**

> Moreover, a layer-wise multi-modal fusion strategy effectively exploits the correlations among multiple modalities, where a Mixed Fusion Block (MFB) is proposed to adaptively weight different fusion strategies.

**28. [Hi-Net: Hybrid-Fusion Network for Multi-Modal MR Image Synthesis](https://openalex.org/W3007486523)**

> Extensive experiments demonstrate the proposed model outperforms other state-of-the-art medical image synthesis methods.

**29. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**30. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> By analyzing the accuracy of each sensor on different types of activity, we elaborate custom weights for multimodal sensor fusion that reflect the characteristic of individual activities.
