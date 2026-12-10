# What fusion strategies preserve prediction quality under incomplete sensor modalities?

## Findings

“While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.” [W4289550913](https://openalex.org/W4289550913)

“A novel hybrid fusion scheme is then proposed to combine soft and hard fusion to push the classification performances to approximately 96% accuracy in identifying continuous activities and fall events.” [W2979637742](https://openalex.org/W2979637742)

“Our experimental results show that by combining the measurements from both sensor systems, we could accurately discriminate between stressful and neutral situations during a controlled Trier social stress test (TSST).” [W2368514363](https://openalex.org/W2368514363)

“Our results show that the framework can be applied to homogeneous sensor modalities, but can also fuse multimodal sensors to improve performance.” [W2270470215](https://openalex.org/W2270470215)

“We propose Modality-DTA, a novel deep learning method for DTA prediction that leverages the multimodality of drugs and targets.” [W4295298624](https://openalex.org/W4295298624)

## Research directions

Compare Attend and Discriminate with state-of-the-art methods, measuring improved human activity recognition accuracy and minimal intra-class representation differences whilst maximising inter-class differences to. [W3144294392](https://openalex.org/W3144294392)

Compare Modality-DTA with state-of-the-art methods, measuring improved drug-target affinity prediction accuracy. [W4295298624](https://openalex.org/W4295298624)

## Open questions

- What is the impact of sensor modality diversity on the accuracy of multimodal sensor fusion in human activity recognition?
- How does the proposed adaptive fusion scheme in RGB-D salient object detection improve the detection of salient objects compared to single modality approaches?

## Source excerpts

**1. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.

**2. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> We evaluate the effectiveness of COCOA against eight recently introduced state-of-the-art self-supervised models, and two supervised baselines across five public datasets.

**3. [Adaptive Context-Aware Multi-Modal Network for Depth Completion](https://openalex.org/W3080631149)**

> The proposed strategy preserves the original information for one modality and also absorbs complementary information from the other through learning the adaptive gating weights.

**4. [Wearable Camera- and Accelerometer-Based Fall Detection on Portable Devices](https://openalex.org/W2290180986)**

> Moreover, a camera provides an abundance of information, and the results presented here show that fusing camera and accelerometer data not only increases the detection rate, but also decreases the number of false alarms compared to only accelerometer-based or only camera-based systems.

**5. [Wearable Camera- and Accelerometer-Based Fall Detection on Portable Devices](https://openalex.org/W2290180986)**

> Experimental results show that the proposed method outperforms using original HOG and modified HOG, and provides lower false positive rates for the camera-based detection.

**6. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**7. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> A novel hybrid fusion scheme is then proposed to combine soft and hard fusion to push the classification performances to approximately 96% accuracy in identifying continuous activities and fall events.

**8. [Attend and Discriminate: Beyond the State-of-the-Art for Human Activity Recognition Using Wearable Sensors](https://openalex.org/W3144294392)**

> We propose: i) learning to exploit the latent relationships between multi-channel sensor modalities and specific activities; ii) investigating the effectiveness of data-agnostic augmentation for multi-modal sensor data streams to regularize deep HAR models; and iii) incorporating a classification loss criterion to encourage minimal intra-class representation differences whilst maximising inter-class differences to achieve more discriminative features.

**9. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**10. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> From the experiment results, we identify that activity data with sampling rate as low as 10 Hz from four sensors at both sides of wrists, right ankle, and waist is sufficient in recognizing Activities of Daily Living (ADLs) including eating and driving activity.

**11. [Stress Detection Using Wearable Physiological and Sociometric Sensors](https://openalex.org/W2368514363)**

> Our experimental results show that by combining the measurements from both sensor systems, we could accurately discriminate between stressful and neutral situations during a controlled Trier social stress test (TSST).

**12. [A comprehensive investigation of multimodal deep learning fusion strategies for breast cancer classification](https://openalex.org/W4403343918)**

> The analysis of selected papers has revealed a compelling trend: the emergence of new modalities and combinations that were previously unexplored in the context of breast cancer classification.

**13. [A comprehensive investigation of multimodal deep learning fusion strategies for breast cancer classification](https://openalex.org/W4403343918)**

> The prevalence of deep learning models underscores their success in autonomously discerning complex patterns, offering a substantial departure from traditional machine learning approaches.

**14. [Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition](https://openalex.org/W2270470215)**

> Based on the recent success of recurrent neural networks for time series domains, we propose a generic deep framework for activity recognition based on convolutional and LSTM recurrent units, which: (i) is suitable for multimodal wearable sensors; (ii) can perform sensor fusion naturally; (iii) does not require expert knowledge in designing features; and (iv) explicitly models the temporal dynamics of feature activations.

**15. [Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition](https://openalex.org/W2270470215)**

> Our results show that the framework can be applied to homogeneous sensor modalities, but can also fuse multimodal sensors to improve performance.

**16. [Adaptive Fusion for RGB-D Salient Object Detection](https://openalex.org/W2907643346)**

> RGB-D (red, green, blue, and depth) salient object detection aims to identify the most visually distinctive objects in a pair of color and depth images.

**17. [Adaptive Fusion for RGB-D Salient Object Detection](https://openalex.org/W2907643346)**

> Based upon an observation that most of the salient objects may stand out at least in one modality, this paper proposes an adaptive fusion scheme to fuse saliency predictions generated from two modalities.

**18. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> A decision-level fusion is then performed.

**19. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> A simple way to solve this problem is to use multiple Kinect sensors in a workspace and combine the measurements from the different sensors.

**20. [Multiple Kinect Sensor Fusion for Human Skeleton Tracking Using Kalman Filtering](https://openalex.org/W2332287460)**

> Our contribution is to propose a method to determine the reliability of each tracked 3D position of a joint and then combine multiple observations based on measurement confidence.

**21. [Modality-DTA: Multimodality Fusion Strategy for Drug–Target Affinity Prediction](https://openalex.org/W4295298624)**

> We propose Modality-DTA, a novel deep learning method for DTA prediction that leverages the multimodality of drugs and targets.

**22. [Modality-DTA: Multimodality Fusion Strategy for Drug–Target Affinity Prediction](https://openalex.org/W4295298624)**

> We further find that the drug modality Morgan fingerprint and the target modality generated by one-hot-encoding play the most significant roles.
