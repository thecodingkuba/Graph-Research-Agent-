# What fusion strategies preserve prediction quality under incomplete sensor modalities?

## Findings

“While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.” [W4289550913](https://openalex.org/W4289550913)

“Our results in multiple chemical translation and molecular property prediction tasks demonstrate that proper tokenization has a significant impact on prediction quality.” [W4378715362](https://openalex.org/W4378715362)

“Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.” [W4386920567](https://openalex.org/W4386920567)

## Research directions

Compare COCOA with state-of-the-art self-supervised models and supervised baselines, measuring improves prediction quality from multisensor data by minimizing the similarity between irrelevant instances and computing cross-correlation. [W4289550913](https://openalex.org/W4289550913) [W4285083380](https://openalex.org/W4285083380)

Compare Unified Multi-Modal Image Synthesis with no specific comparator mentioned, measuring improves missing modality imputation by exploiting both modality-invariant and specific information. [W4400411373](https://openalex.org/W4400411373)

## Open questions

- What is the impact of the proposed fusion strategies on the robustness of the models in challenging environments?
- How does the hybrid fusion strategy in MMDTA enhance the prediction of drug-target affinity compared to the modality-DTA method?

## Source excerpts

**1. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.

**2. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> We evaluate the effectiveness of COCOA against eight recently introduced state-of-the-art self-supervised models, and two supervised baselines across five public datasets.

**3. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> To address this issue, in this paper, we propose a novel unified multi-modal image synthesis method for missing modality imputation.

**4. [Unified Multi-Modal Image Synthesis for Missing Modality Imputation](https://openalex.org/W4400411373)**

> To this end, we specifically design a Commonality- and Discrepancy-Sensitive Encoder for the generator to exploit both modality-invariant and specific information contained in input modalities.

**5. [Improving the quality of chemical language model outcomes with atom-in-SMILES tokenization](https://openalex.org/W4378715362)**

> To address this issue, we developed the atom-in-SMILES tokenization scheme that eliminates ambiguities in the generic nature of SMILES tokens.

**6. [Improving the quality of chemical language model outcomes with atom-in-SMILES tokenization](https://openalex.org/W4378715362)**

> Our results in multiple chemical translation and molecular property prediction tasks demonstrate that proper tokenization has a significant impact on prediction quality.

**7. [SVIn2: A multi-sensor fusion-based underwater SLAM system](https://openalex.org/W4285083380)**

> Our approach combats the weaknesses of previous approaches by utilizing additional sensors and exploiting their complementary characteristics.

**8. [Wearable Camera- and Accelerometer-Based Fall Detection on Portable Devices](https://openalex.org/W2290180986)**

> Moreover, a camera provides an abundance of information, and the results presented here show that fusing camera and accelerometer data not only increases the detection rate, but also decreases the number of false alarms compared to only accelerometer-based or only camera-based systems.

**9. [Wearable Camera- and Accelerometer-Based Fall Detection on Portable Devices](https://openalex.org/W2290180986)**

> Experimental results show that the proposed method outperforms using original HOG and modified HOG, and provides lower false positive rates for the camera-based detection.

**10. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> Compared to the original method, the new approach now models the gyroscope bias and is robust to it.

**11. [Simultaneous State Initialization and Gyroscope Bias Calibration in Visual Inertial Aided Navigation](https://openalex.org/W2314596443)**

> We show that the gyroscope bias, not accounted for in [1], significantly affects the performance of the method.

**12. [Attend and Discriminate: Beyond the State-of-the-Art for Human Activity Recognition Using Wearable Sensors](https://openalex.org/W3144294392)**

> We propose: i) learning to exploit the latent relationships between multi-channel sensor modalities and specific activities; ii) investigating the effectiveness of data-agnostic augmentation for multi-modal sensor data streams to regularize deep HAR models; and iii) incorporating a classification loss criterion to encourage minimal intra-class representation differences whilst maximising inter-class differences to achieve more discriminative features.

**13. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Multi-sensor fusion using the most popular three types of sensors (e.g., visual sensor, LiDAR sensor, and IMU) is becoming ubiquitous in SLAM, in part because of the complementary sensing capabilities and the inevitable shortages (e.g., low precision and long-term drift) of the stand-alone sensor in challenging environments.

**14. [Camera, LiDAR, and IMU Based Multi-Sensor Fusion SLAM: A Survey](https://openalex.org/W4386920567)**

> Secondly, the state-of-the-art algorithms of different multi-sensor fusion algorithms are given.

**15. [MMDTA: A Multimodal Deep Model for Drug-Target Affinity with a Hybrid Fusion Strategy](https://openalex.org/W4386084749)**

> In this study, we proposed a multimodal deep model named MMDTA, which integrated the heterogeneous information from various modalities of drugs and targets using a hybrid fusion strategy to enhance DTA prediction.

**16. [MMDTA: A Multimodal Deep Model for Drug-Target Affinity with a Hybrid Fusion Strategy](https://openalex.org/W4386084749)**

> It then utilized a hybrid fusion strategy to combine and complement the extracted heterogeneous information, resulting in the fused modal information for predicting drug-target affinity through the fully connected (FC) layers.

**17. [Modality-DTA: Multimodality Fusion Strategy for Drug–Target Affinity Prediction](https://openalex.org/W4295298624)**

> We propose Modality-DTA, a novel deep learning method for DTA prediction that leverages the multimodality of drugs and targets.
