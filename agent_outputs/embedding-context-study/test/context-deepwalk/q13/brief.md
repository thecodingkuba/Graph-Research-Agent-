# What fusion strategies preserve prediction quality under incomplete sensor modalities?

## Findings

“Therefore, it is possible to guarantee medical relevance and achieve improved clinical outcomes by combining several modalities.” [W4403343918](https://openalex.org/W4403343918)

“Inspired by neural plasticity, DOFA utilizes a wavelength-conditioned dynamic hypernetwork to process inputs from five distinct satellite sensors flexibly.” [W4393178589](https://openalex.org/W4393178589)

“By continually pretraining on five EO modalities, DOFA achieves state-of-the-art performance across multiple downstream tasks and generalizes well to unseen modalities.” [W4393178589](https://openalex.org/W4393178589)

“We introduce an integrated precise LiDAR, Inertial, and Visual (LIV) multimodal sensor fused mapping system that builds on the differentiable Gaussians to improve the mapping fidelity, quality, and structural accuracy.” [W4396853098](https://openalex.org/W4396853098)

“This system leverages the complementary characteristics of LiDAR and visual data to capture the geometric structures of large-scale 3D scenes and restore their visual surface information with high fidelity.” [W4396853098](https://openalex.org/W4396853098)

## Research directions

Compare Attend and Discriminate with state-of-the-art, measuring improved classification performance and more discriminative features for multi-modal sensor data streams. [W3144294392](https://openalex.org/W3144294392) [W2246021102](https://openalex.org/W2246021102)

Compare Unified Multi-Modal Image Synthesis with state-of-the-art, measuring improved imputation of missing modality. [W4400411373](https://openalex.org/W4400411373)

## Open questions

- What is the impact of the proposed Attend and Discriminate method on the robustness of multi-modal sensor data streams?
- How does the Unified Multi-Modal Image Synthesis method compare to existing techniques in terms of imputation accuracy for missing modality?

## Source excerpts

**1. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.

**2. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> We evaluate the effectiveness of COCOA against eight recently introduced state-of-the-art self-supervised models, and two supervised baselines across five public datasets.

**3. [Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition](https://openalex.org/W2270470215)**

> Our results show that the framework can be applied to homogeneous sensor modalities, but can also fuse multimodal sensors to improve performance.

**4. [Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition](https://openalex.org/W2270470215)**

> We characterise key architectural hyperparameters' influence on performance to provide insights about their optimisation.

**5. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**6. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> By analyzing the accuracy of each sensor on different types of activity, we elaborate custom weights for multimodal sensor fusion that reflect the characteristic of individual activities.

**7. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> To address this issue, in this paper, we propose a novel unified multi-modal image synthesis method for missing modality imputation.

**8. [Attend and Discriminate: Beyond the State-of-the-Art for Human Activity Recognition Using Wearable Sensors](https://openalex.org/W3144294392)**

> We propose: i) learning to exploit the latent relationships between multi-channel sensor modalities and specific activities; ii) investigating the effectiveness of data-agnostic augmentation for multi-modal sensor data streams to regularize deep HAR models; and iii) incorporating a classification loss criterion to encourage minimal intra-class representation differences whilst maximising inter-class differences to achieve more discriminative features.

**9. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> The overall classification rate of the developed real-time system is shown to be >97%, which is at least 9% higher than when each sensing modality is used individually.

**10. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**11. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The developed hybrid-fusion approach is capable of stabilizing the classification performance among different participants in terms of reducing accuracy variance of up to 18.1% and increasing minimum, worst-case accuracy up to 16.2%.

**12. [A comprehensive investigation of multimodal deep learning fusion strategies for breast cancer classification](https://openalex.org/W4403343918)**

> Therefore, it is possible to guarantee medical relevance and achieve improved clinical outcomes by combining several modalities.

**13. [Neural Plasticity-Inspired Multimodal Foundation Model for Earth Observation](https://openalex.org/W4393178589)**

> Inspired by neural plasticity, DOFA utilizes a wavelength-conditioned dynamic hypernetwork to process inputs from five distinct satellite sensors flexibly.

**14. [Neural Plasticity-Inspired Multimodal Foundation Model for Earth Observation](https://openalex.org/W4393178589)**

> By continually pretraining on five EO modalities, DOFA achieves state-of-the-art performance across multiple downstream tasks and generalizes well to unseen modalities.

**15. [R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual Tightly-Coupled State Estimator and Mapping](https://openalex.org/W3181051035)**

> Taking advantage of measurements from all individual sensors, our algorithm is robust enough to various visual failure, LiDAR-degenerated scenarios, and is able to run in real time on an on-board computation platform, as shown by extensive experiments conducted in indoor, outdoor, and mixed environments of different scale (see attached video).

**16. [R $^2$ LIVE: A Robust, Real-Time, LiDAR-Inertial-Visual Tightly-Coupled State Estimator and Mapping](https://openalex.org/W3181051035)**

> Moreover, the results show that our proposed framework can improve the accuracy of state-of-the-art LiDAR-inertial or visual-inertial odometry.

**17. [A Lightweight Fusion Strategy With Enhanced Interlayer Feature Correlation for Small Object Detection](https://openalex.org/W4402402063)**

> To address this issue and efficiently utilize the limited computational resources, we propose a lightweight fusion strategy based on enhanced interlayer feature correlation (EFC) to replace the traditional feature fusion strategy in feature pyramid network (FPN).

**18. [A Lightweight Fusion Strategy With Enhanced Interlayer Feature Correlation for Small Object Detection](https://openalex.org/W4402402063)**

> In EFC, the grouped feature focus unit (GFF) enhances the feature correlation of each layer by focusing on the contextual information of different features.

**19. [MMDTA: A Multimodal Deep Model for Drug-Target Affinity with a Hybrid Fusion Strategy](https://openalex.org/W4386084749)**

> In this study, we proposed a multimodal deep model named MMDTA, which integrated the heterogeneous information from various modalities of drugs and targets using a hybrid fusion strategy to enhance DTA prediction.

**20. [MMDTA: A Multimodal Deep Model for Drug-Target Affinity with a Hybrid Fusion Strategy](https://openalex.org/W4386084749)**

> Experimental results demonstrated that MMDTA outperformed the competitive state-of-the-art deep learning models on the widely used benchmark data sets, particularly with a significantly improved key evaluation metric, Root Mean Square Error (RMSE).

**21. [Modality-DTA: Multimodality Fusion Strategy for Drug–Target Affinity Prediction](https://openalex.org/W4295298624)**

> We propose Modality-DTA, a novel deep learning method for DTA prediction that leverages the multimodality of drugs and targets.

**22. [Modality-DTA: Multimodality Fusion Strategy for Drug–Target Affinity Prediction](https://openalex.org/W4295298624)**

> We further find that the drug modality Morgan fingerprint and the target modality generated by one-hot-encoding play the most significant roles.

**23. [LIV-GaussMap: LiDAR-Inertial-Visual Fusion for Real-Time 3D Radiance Field Map Rendering](https://openalex.org/W4396853098)**

> We introduce an integrated precise LiDAR, Inertial, and Visual (LIV) multimodal sensor fused mapping system that builds on the differentiable Gaussians to improve the mapping fidelity, quality, and structural accuracy.

**24. [LIV-GaussMap: LiDAR-Inertial-Visual Fusion for Real-Time 3D Radiance Field Map Rendering](https://openalex.org/W4396853098)**

> This system leverages the complementary characteristics of LiDAR and visual data to capture the geometric structures of large-scale 3D scenes and restore their visual surface information with high fidelity.

**25. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> Therefore, we introduce a new method to automatically estimate this bias.

**26. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> Compared to the original method, the new approach now models the gyroscope bias and is robust to it.
