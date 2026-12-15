# Experiment 3: ResNet50 Transfer Learning Model Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Model Architecture**: Pretrained ResNet50 (ImageNet-1K V2 weights) with Staged Classifier Fine-Tuning  
**Execution Date**: 2026-11-16 16:47:06  
**Model Checkpoint**: `Models/classification/best_resnet50_model.pt`  

---

## 1. Executive Summary & 3-Way Model Benchmark

To maintain rigorous scientific standards, performance across all three experiments is compared under two clearly distinguished criteria:
1. **Best-Checkpoint Comparison**: Models evaluated at the checkpoint selected by the early-stopping rule (**minimum validation loss**).
2. **Peak-Metric Comparison**: Highest validation accuracy achieved at any epoch during training.

### Table 1A: Best-Checkpoint Comparison (Minimum Validation Loss Rule)

| Evaluation Metric | Baseline Custom CNN (Exp 1) | MobileNetV2 (Exp 2) | ResNet50 (Exp 3) | Top Performer |
| :--- | :---: | :---: | :---: | :---: |
| **Model Family** | 4-Block Plain CNN | Inverted Residuals | Deep Residual Network | — |
| **Optimal Checkpoint Epoch** | Epoch 1 | Epoch 7 | **Epoch 8** | — |
| **Validation Loss** | 2.1508 | 2.0626 | **2.1152** | MobileNetV2 |
| **Checkpoint Validation Accuracy** | 6.90% (2 / 29) | 48.28% (14 / 29) | **51.72%** (15 / 29) | ResNet50 |
| **Validation Macro F1** | 0.0185 | 0.3441 | **0.3993** | ResNet50 |
| **Validation Weighted F1** | 0.0307 | 0.4514 | **0.5198** | ResNet50 |
| **Final Training Accuracy** | 31.09% | 78.15% | **87.39%** | ResNet50 |

---

### Table 1B: Peak-Metric Comparison (Maximum Validation Accuracy Reached)

| Metric | Baseline Custom CNN (Exp 1) | MobileNetV2 (Exp 2) | ResNet50 (Exp 3) |
| :--- | :---: | :---: | :---: |
| **Peak Validation Accuracy** | 37.93% (Epoch 6) | 51.72% (Epoch 6, 9, 13–15) | **65.52%** (Epoch 11) |
| **Validation Loss at Peak** | 2.9506 (Uncalibrated) | 2.0636 (Calibrated) | **2.2081** |
| **Training Accuracy at Peak** | 32.77% | 45.38% - 78.15% | **78.15%** |

---

### 1.1 Distinction Between Best Validation Loss and Peak Validation Accuracy

* In a small validation cohort ($n = 29$), each specimen represents $\approx 3.45\%$ of accuracy.
* While peak accuracy reached **65.52%**, the checkpoint with **minimum validation loss** was selected at **Epoch 8** (51.72% accuracy, Val Loss: 2.1152) because Cross-Entropy Loss measures continuous probability calibration across all 8 classes rather than thresholded argmax decisions.

---

## 2. Experimental Architecture & Hyperparameters

| Hyperparameter / Specification | Configuration |
| :--- | :--- |
| **Input Image Dimensions** | 224 x 224 x 3 (RGB) |
| **Normalization** | ImageNet Mean `[0.485, 0.456, 0.406]` & Std `[0.229, 0.224, 0.225]` |
| **Data Augmentation** | Training-only: Horizontal/vertical flip, rotation &plusmn;15&deg;, color jitter |
| **Backbone Architecture** | Torchvision ResNet50 (`ResNet50_Weights.IMAGENET1K_V2`) |
| **Classifier Head** | `nn.Sequential(nn.Dropout(p=0.3), nn.Linear(2048, 8))` |
| **BatchNorm Handling** | Locked in evaluation mode across all phases (ImageNet statistics preserved) |
| **Loss Function** | Class-Weighted Cross-Entropy Loss |
| **Optimizer** | AdamW (Weight Decay: 1e-4) |
| **Phase 1 (Epochs 1-8)** | Backbone frozen; Head trained at `lr=0.0003` |
| **Phase 2 (Epochs 9-30)** | `layer4` unfrozen at `lr=1e-05`, Head at `lr=5.9999999999999995e-05` |
| **Batch Size** | 16 |
| **Early Stopping** | Patience = 7 epochs monitored on validation loss |
| **Compute Device** | cpu |

---

## 3. Class-Wise Validation Performance Breakdown

Evaluated strictly on held-out `annotations/validation.csv` ($n = 29$) using the verified checkpoint (`Models/classification/best_resnet50_model.pt`, Epoch 8):

| Class ID | Acronym | Full Scientific / Common Name | Precision | Recall | F1-Score | Validation Support ($n$) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| 0 | `PB (Callosobruchus)` | Callosobruchus sp (pulse beetle_PB) | 0.800 | 0.889 | 0.842 | 9 |
| 1 | `SAPB (C. dimidiatus)` | carpophilius dimidiatus (sap beetle_SAPB) | 1.000 | 0.500 | 0.667 | 2 |
| 2 | `SB (C. dimidiatus)` | carpophilius dimidiatus (sap beetle_SB) | 0.500 | 0.333 | 0.400 | 6 |
| 3 | `CB (L. serricorne)` | Lasioderma serricorne (cigarette beetle_CB) | 0.000 | 0.000 | 0.000 | 1 |
| 4 | `STB (O. surinamensis)` | Oryzaephilus surinamensis  (saw tooth beetle_STB) | 0.000 | 0.000 | 0.000 | 2 |
| 5 | `LGB (R. dominica)` | Rhyzopertha dominica (lesser grain borer_LGB) | 0.200 | 1.000 | 0.333 | 1 |
| 6 | `SZ (Sitophilus sp)` | Sitophilus sp (maize weevil_SZ) | 0.667 | 0.667 | 0.667 | 3 |
| 7 | `RFB (Tribolium sp)` | Tribolium sp (rust red flour beetle_RFB | 0.500 | 0.200 | 0.286 | 5 |

| - | **Macro Average** | **All 8 Classes** | **0.458** | **0.449** | **0.399** | **29** |
| - | **Weighted Average** | **All 8 Classes** | **0.583** | **0.517** | **0.520** | **29** |

---

## 4. Documentation of the Two Carpophilus dimidiatus Subcategories

Both subcategories are documented separately in this 8-class taxonomy:

| Subcategory | Host Grain | Collection Location | Modality Distribution | Train Count | Val Count | Test Count | Total |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `carpophilius dimidiatus (sap beetle_SAPB)` | Groundnut | Shivamogga | 12 phone, 3 microscopic | 11 | 2 | 2 | 15 |
| `carpophilius dimidiatus (sap beetle_SB)` | Flour | Shivamogga | 16 phone, 4 microscopic | 11 | 6 | 3 | 20 |

---

## 5. Training History Summary

| Epoch | Optimization Phase | Training Loss | Training Acc (%) | Validation Loss | Validation Acc (%) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | Phase 1 (Frozen Backbone) | 2.0626 | 32.77% | 2.1464 | 31.03% |
| 2 | Phase 1 (Frozen Backbone) | 1.9865 | 40.34% | 2.1461 | 31.03% |
| 3 | Phase 1 (Frozen Backbone) | 1.8855 | 47.90% | 2.1387 | 37.93% |
| 4 | Phase 1 (Frozen Backbone) | 1.8078 | 48.74% | 2.1308 | 41.38% |
| 5 | Phase 1 (Frozen Backbone) | 1.7224 | 52.10% | 2.1262 | 44.83% |
| 6 | Phase 1 (Frozen Backbone) | 1.6214 | 66.39% | 2.1220 | 48.28% |
| 7 | Phase 1 (Frozen Backbone) | 1.5598 | 69.75% | 2.1175 | 48.28% |
| **8** | Phase 1 (Frozen Backbone) | 1.5154 | 66.39% | **2.1152** | **51.72%** |
| 9 | Phase 2 (Fine-Tuning layer4) | 1.4270 | 68.91% | 2.1258 | 51.72% |
| 10 | Phase 2 (Fine-Tuning layer4) | 1.2014 | 73.11% | 2.1528 | 58.62% |
| 11 | Phase 2 (Fine-Tuning layer4) | 1.0773 | 78.15% | 2.2081 | 65.52% |
| 12 | Phase 2 (Fine-Tuning layer4) | 0.9046 | 79.83% | 2.2221 | 62.07% |
| 13 | Phase 2 (Fine-Tuning layer4) | 0.8121 | 78.99% | 2.2057 | 62.07% |
| 14 | Phase 2 (Fine-Tuning layer4) | 0.6879 | 87.39% | 2.2763 | 65.52% |
| 15 | Phase 2 (Fine-Tuning layer4) | 0.5569 | 87.39% | 2.4080 | 65.52% |

---

## 6. Visual Artifacts

1. **Learning Curves**: `Output/figures/resnet50_training_curves.png` illustrates training/validation loss and classification accuracy over both optimization phases.
2. **Confusion Matrix**: `Output/figures/resnet50_confusion_matrix.png` provides an 8x8 contingency matrix identifying correct vs confused predictions on the validation set.

---

## 7. Confirmation of Test Set Isolation

- `annotations/test.csv` ($n = 27$ images) was **never read, loaded, or evaluated** during training, checkpoint selection, or validation.
- Test data remains strictly isolated for final benchmark evaluation.
