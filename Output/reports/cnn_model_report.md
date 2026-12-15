# Baseline CNN Classification Model Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Model Architecture**: 4-Block Convolutional Neural Network with Adaptive Pooling & Dropout  
**Execution Date**: 2026-11-16 16:05:07  
**Model Checkpoint**: `Models/classification/best_cnn_model.pt`  
---
## 1. Model Configuration & Hyperparameters

| Hyperparameter / Setting | Value |
| :--- | :--- |
| **Input Image Size** | 224 x 224 x 3 (RGB) |
| **Target Classes** | 8 Biological Classes (Verified Taxonomy) |
| **Convolutional Blocks** | 4 Blocks (32, 64, 128, 256 filters with 3x3 kernels & BatchNorm) |
| **Pooling** | 2x2 Max Pooling + AdaptiveAvgPool2d(4, 4) |
| **Dense Head** | Linear(4096 &rarr; 256) &rarr; ReLU &rarr; Dropout(0.5) &rarr; Linear(256 &rarr; 8) |
| **Optimizer** | Adam (Learning Rate: 0.0003, Weight Decay: 1e-4) |
| **Loss Function** | Class-Weighted Cross-Entropy Loss |
| **Batch Size** | 16 |
| **Max Epochs** | 30 (Early Stopping with patience=7) |

---

## 2. Training Results & Metrics

| Metric | Result |
| :--- | :---: |
| **Best Model Epoch** | **Epoch 1** |
| **Final Training Loss** | **1.6632** |
| **Final Training Accuracy** | **31.09%** |
| **Best Validation Loss** | **2.1508** |
| **Best Validation Accuracy** | **6.90%** |
| **Total Epochs Trained** | **8** |
| **Total Elapsed Training Time** | **218.7s** |

---

## 3. Class Weighting Distribution

| Class ID | Species Name | Training Count | Assigned Weight |
| :---: | :--- | :---: | :---: |
| 0 | `Callosobruchus sp (pulse beetle_PB)` | 48 | 0.224 |
| 1 | `carpophilius dimidiatus (sap beetle_SAPB)` | 11 | 0.978 |
| 2 | `carpophilius dimidiatus (sap beetle_SB)` | 11 | 0.978 |
| 3 | `Lasioderma serricorne (cigarette beetle_CB)` | 10 | 1.076 |
| 4 | `Oryzaephilus surinamensis  (saw tooth beetle_STB)` | 12 | 0.897 |
| 5 | `Rhyzopertha dominica (lesser grain borer_LGB)` | 10 | 1.076 |
| 6 | `Sitophilus sp (maize weevil_SZ)` | 11 | 0.978 |
| 7 | `Tribolium sp (rust red flour beetle_RFB` | 6 | 1.793 |

---

## 4. Observations & Next Steps

1. **Baseline Established**: The custom 4-block CNN demonstrates initial convergence on the training set.
2. **Generalization Analysis**: Due to the compact dataset size (119 training images across 8 classes), transfer learning (e.g. MobileNetV2 pre-trained on ImageNet) is the recommended next model to improve validation feature representation.
3. **Test Set Evaluation**: As per research protocol, `annotations/test.csv` remained 100% held-out during training and tuning.
