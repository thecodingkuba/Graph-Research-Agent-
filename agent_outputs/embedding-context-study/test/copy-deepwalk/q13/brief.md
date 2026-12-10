# What fusion strategies preserve prediction quality under incomplete sensor modalities?

## Findings

“While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.” [W4289550913](https://openalex.org/W4289550913)

“Modality-DTA reduces the mean square error by 15.7% and improves the area under the precisionrecall curve by 12.74% in the Davis dataset.” [W4295298624](https://openalex.org/W4295298624)

“We propose: i) learning to exploit the latent relationships between multi-channel sensor modalities and specific activities; ii) investigating the effectiveness of data-agnostic augmentation for multi-modal sensor data streams to regularize deep HAR models; and iii) incorporating a classification loss criterion to encourage minimal intra-class representation differences whilst maximising inter-class differences to achieve more discriminative features.” [W3144294392](https://openalex.org/W3144294392)

“We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.” [W2940096514](https://openalex.org/W2940096514)

“Experimental results demonstrated that MMDTA outperformed the competitive state-of-the-art deep learning models on the widely used benchmark data sets, particularly with a significantly improved key evaluation metric, Root Mean Square Error (RMSE).” [W4386084749](https://openalex.org/W4386084749)

## Research directions

Compare Attend and Discriminate with State-of-the-art deep learning models, measuring More discriminative features. [W2258703375](https://openalex.org/W2258703375) [W3144294392](https://openalex.org/W3144294392)

Compare Two-level ensemble model with Multiple sensor modalities, measuring Improved classification performance. [W2940096514](https://openalex.org/W2940096514)

## Open questions

- How does the hybrid fusion strategy in MMDTA improve drug-target affinity prediction?
- What is the impact of using a decision-level fusion in A Real-Time Human Action Recognition System?

## Source excerpts

**1. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> While existing CL methods are limited to learning from one or two data sources, we propose COCOA (Cross mOdality COntrastive leArning), a self-supervised model that employs a novel objective function to learn quality representations from multisensor data by computing the cross-correlation between different data modalities and minimizing the similarity between irrelevant instances.

**2. [COCOA: Cross Modality Contrastive Learning for Sensor Data](https://openalex.org/W4289550913)**

> We evaluate the effectiveness of COCOA against eight recently introduced state-of-the-art self-supervised models, and two supervised baselines across five public datasets.

**3. [From Data Acquisition to Data Fusion: A Comprehensive Review and a Roadmap for the Identification of Activities of Daily Living Using Mobile Devices](https://openalex.org/W2258703375)**

> Sensor data fusion techniques are used to consolidate the data collected from several sensors, increasing the reliability of the algorithms for the identification of the different activities.

**4. [From Data Acquisition to Data Fusion: A Comprehensive Review and a Roadmap for the Identification of Activities of Daily Living Using Mobile Devices](https://openalex.org/W2258703375)**

> The main purpose of this paper is to present an overview of the state of the art to identify examples of sensor data fusion techniques that can be applied to the sensors available in mobile devices aiming to identify activities of daily living (ADLs).

**5. [Modality-DTA: Multimodality Fusion Strategy for Drug–Target Affinity Prediction](https://openalex.org/W4295298624)**

> Multimodality data provide different kinds of information, with complementary roles for DTA prediction.

**6. [Modality-DTA: Multimodality Fusion Strategy for Drug–Target Affinity Prediction](https://openalex.org/W4295298624)**

> Modality-DTA reduces the mean square error by 15.7% and improves the area under the precisionrecall curve by 12.74% in the Davis dataset.

**7. [Attend and Discriminate: Beyond the State-of-the-Art for Human Activity Recognition Using Wearable Sensors](https://openalex.org/W3144294392)**

> We propose: i) learning to exploit the latent relationships between multi-channel sensor modalities and specific activities; ii) investigating the effectiveness of data-agnostic augmentation for multi-modal sensor data streams to regularize deep HAR models; and iii) incorporating a classification loss criterion to encourage minimal intra-class representation differences whilst maximising inter-class differences to achieve more discriminative features.

**8. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> We adopt a two-level ensemble model to combine class-probabilities of multiple sensor modalities, and demonstrate that a classifier-level sensor fusion technique can improve the classification performance.

**9. [Sensor Data Acquisition and Multimodal Sensor Fusion for Human Activity Recognition Using Deep Learning](https://openalex.org/W2940096514)**

> From the experiment results, we identify that activity data with sampling rate as low as 10 Hz from four sensors at both sides of wrists, right ankle, and waist is sufficient in recognizing Activities of Daily Living (ADLs) including eating and driving activity.

**10. [MMDTA: A Multimodal Deep Model for Drug-Target Affinity with a Hybrid Fusion Strategy](https://openalex.org/W4386084749)**

> In this study, we proposed a multimodal deep model named MMDTA, which integrated the heterogeneous information from various modalities of drugs and targets using a hybrid fusion strategy to enhance DTA prediction.

**11. [MMDTA: A Multimodal Deep Model for Drug-Target Affinity with a Hybrid Fusion Strategy](https://openalex.org/W4386084749)**

> Experimental results demonstrated that MMDTA outperformed the competitive state-of-the-art deep learning models on the widely used benchmark data sets, particularly with a significantly improved key evaluation metric, Root Mean Square Error (RMSE).

**12. [Deep learning analysis of mobile physiological, environmental and location sensor data for emotion detection](https://openalex.org/W2898242330)**

> Our approach employs a series of learning algorithms including a hybrid approach using Convolutional Neural Network and Long Short-term Memory Recurrent Neural Network (CNN-LSTM) on the raw sensor data, eliminating the needs for manual feature extraction and engineering.

**13. [Towards unravelling the relationship between on-body, environmental and emotion data using sensor information fusion approach](https://openalex.org/W2617151543)**

> To the best of our knowledge this work presents the first attempt at fusing and modelling data from environmental and physiological sources collected from sensors in a real-world setting.

**14. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> The proposed bi-LSTM implements soft feature fusion between wearable sensors and radar data, as well as two robust hard-fusion methods using the confusion matrices of both sensors.

**15. [Bi-LSTM Network for Multimodal Continuous Human Activity Recognition and Fall Detection](https://openalex.org/W2979637742)**

> A novel hybrid fusion scheme is then proposed to combine soft and hard fusion to push the classification performances to approximately 96% accuracy in identifying continuous activities and fall events.

**16. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> A decision-level fusion is then performed.

**17. [A Real-Time Human Action Recognition System Using Depth and Inertial Sensor Fusion](https://openalex.org/W2246021102)**

> The overall classification rate of the developed real-time system is shown to be >97%, which is at least 9% higher than when each sensing modality is used individually.
