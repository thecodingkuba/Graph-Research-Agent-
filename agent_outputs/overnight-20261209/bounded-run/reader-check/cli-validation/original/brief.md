# How does model distillation reduce inference cost while retaining prediction quality?

## Findings

“With 10 distinct participants, the final test accuracy of each model on average receives a 20% gain on top of what's possible without collaboration and is only a few percent lower than the performance each model would have obtained if all private datasets were pooled and made directly available for all participants.” [W2980216952](https://openalex.org/W2980216952)

“We show that quantized shallow students can reach similar accuracy levels to full-precision teacher models, while providing order of magnitude compression, and inference speedup that is linear in the depth reduction.” [W2787752464](https://openalex.org/W2787752464)

## Research directions

Compare quantized distillation with full-precision teacher models, measuring compression and inference speedup. [W2980216952](https://openalex.org/W2980216952)

Compare knowledge distillation with models obtained without collaboration, measuring test accuracy. [W2980216952](https://openalex.org/W2980216952)

## Open questions

- How does quantization affect the accuracy of the quantized shallow students?
- What is the relationship between the depth reduction and the inference speedup in quantized distillation?

## Source excerpts

**1. [FedMD: Heterogenous Federated Learning via Model Distillation](https://openalex.org/W2980216952)**

> With 10 distinct participants, the final test accuracy of each model on average receives a 20% gain on top of what's possible without collaboration and is only a few percent lower than the performance each model would have obtained if all private datasets were pooled and made directly available for all participants.

**2. [FedMD: Heterogenous Federated Learning via Model Distillation](https://openalex.org/W2980216952)**

> In this work, we use transfer learning and knowledge distillation to develop a universal framework that enables federated learning when each agent owns not only their private data, but also uniquely designed models.

**3. [Model compression via distillation and quantization](https://openalex.org/W2787752464)**

> We show that quantized shallow students can reach similar accuracy levels to full-precision teacher models, while providing order of magnitude compression, and inference speedup that is linear in the depth reduction.

**4. [Model compression via distillation and quantization](https://openalex.org/W2787752464)**

> The first method we propose is called quantized distillation and leverages distillation during the training process, by incorporating distillation loss, expressed with respect to the teacher, into the training of a student network whose weights are quantized to a limited set of levels.
