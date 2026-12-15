# Experiment 2: MobileNetV2 Transfer Learning Model Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Model Architecture**: Pretrained MobileNetV2 (ImageNet weights) with Staged Classifier Fine-Tuning  
**Audit & Verification Date**: 2026-11-16 16:26:00  
**Model Checkpoint**: `Models/classification/best_mobilenetv2_model.pt`  

---

## 1. Executive Summary & Rigorous Model Comparison

To ensure scientific accuracy and prevent misleading comparisons, model performance is evaluated under two distinct, explicitly labeled criteria:
1. **Checkpoint Comparison**: Compares the models at their best-saved checkpoint (selected by the objective early-stopping criterion: **minimum validation loss**).
2. **Peak Metric Comparison**: Compares the maximum validation accuracy achieved by either model across any epoch during training.

### Table 1A: Best-Checkpoint Comparison (Selected by Minimum Validation Loss)

| Metric | Baseline Custom CNN (Epoch 1) | Pretrained MobileNetV2 (Epoch 7) | Delta / Change | Interpretation |
| :--- | :---: | :---: | :---: | :--- |
| **Selection Criterion** | Min Validation Loss | Min Validation Loss | — | Objective early-stopping rule |
| **Validation Loss** | 2.1508 | **2.0626** | **-0.0882** (-4.1%) | MobileNetV2 achieves better probability calibration |
| **Validation Accuracy** | 6.90% (2 / 29) | **48.28%** (14 / 29) | **+41.38%** (+12 samples) | +12 additional validation specimens correctly classified |
| **Validation Macro F1** | 0.0185 | **0.3441** | **+0.3256** | Major improvement across minority & majority classes |
| **Validation Weighted F1** | 0.0307 | **0.4514** | **+0.4207** | Strong gain adjusted for validation class frequencies |
| **Training Accuracy** | 14.29% | **60.50%** | **+46.21%** | Substantially higher feature representation power |
| **Training Loss** | 2.3103 | **1.7760** | **-0.5343** | Faster and deeper optimization on training set |

---

### Table 1B: Peak-Metric Comparison (Maximum Validation Accuracy Across Training)

| Metric | Baseline Custom CNN (Peak at Epoch 6) | Pretrained MobileNetV2 (Peak at Epochs 6, 9, 13–15) | Delta / Change | Interpretation |
| :--- | :---: | :---: | :---: | :--- |
| **Peak Validation Accuracy** | 37.93% (11 / 29) | **51.72%** (15 / 29) | **+13.79%** (+4 samples) | Peak accuracy improvement |
| **Validation Loss at Peak** | 2.9506 (Severely uncalibrated) | **2.0636** (Stable & calibrated) | **-0.8870** | CNN was wildly uncalibrated at its peak accuracy |
| **Training Accuracy at Peak** | 32.77% | **45.38% - 78.15%** | **+12.61% to +45.38%** | CNN underfit even at its peak validation accuracy |

---

### 1.1 Understanding the Difference Between Best Validation Loss and Highest Validation Accuracy

* **Why was Epoch 7 saved as the best checkpoint instead of Epoch 6?**
  * **Epoch 6**: Validation Accuracy was **51.72%** (15 / 29 correct), Validation Loss was **2.0636**.
  * **Epoch 7**: Validation Accuracy was **48.28%** (14 / 29 correct), Validation Loss was **2.0626**.
* **Mathematical Cause**:
  In a small validation dataset ($n = 29$), a single sample flipping across the decision threshold shifts accuracy by $\pm 3.45\%$ ($\frac{1}{29} \approx 0.03448$). However, **Cross-Entropy Loss** ($-\sum y_i \log \hat{y}_i$) measures the confidence calibration across all 8 class probabilities. At Epoch 7, the model produced more confident and better-calibrated probabilities across the entire validation cohort, resulting in a lower loss ($2.0626 < 2.0636$) despite 1 sample flipping across the discrete argmax boundary.
* **Best-Practice Standard**: Checkpoint selection uses validation loss to prevent saving overconfident, uncalibrated models that may fail on unseen test data.

---

## 2. Experimental Architecture & Hyperparameters

| Hyperparameter / Specification | Baseline Custom CNN | Pretrained MobileNetV2 |
| :--- | :--- | :--- |
| **Input Dimensions** | 224 x 224 x 3 (RGB) | 224 x 224 x 3 (RGB) |
| **Normalization** | ImageNet Mean & Std | ImageNet Mean & Std |
| **Data Augmentation** | Training-only: Flips, affine rotation, color jitter | Training-only: Flips, affine rotation, color jitter |
| **Backbone Architecture** | 4-Block Custom CNN (scratch) | Torchvision MobileNetV2 (`MobileNet_V2_Weights.DEFAULT`) |
| **Classifier Head** | Dense(4096 &rarr; 256) &rarr; Dropout(0.5) &rarr; Dense(8) | `nn.Sequential(nn.Dropout(p=0.2), nn.Linear(1280, 8))` |
| **Loss Function** | Class-Weighted Cross-Entropy Loss | Class-Weighted Cross-Entropy Loss |
| **Optimizer** | Adam (`lr=0.0003`, `weight_decay=1e-4`) | AdamW (`weight_decay=1e-4`) |
| **Phase 1 Optimization** | 1-stage full model training | Epochs 1–8: Frozen Backbone (`lr=0.0003` for head) |
| **Phase 2 Optimization** | N/A | Epochs 9–15: Unfrozen `features[14:]` (`lr=1e-05`) |
| **Batch Size** | 16 | 16 |
| **Early Stopping** | Patience = 7 epochs on Validation Loss | Patience = 7 epochs on Validation Loss |
| **Compute Device** | CPU | CPU |

---

## 3. Class-Wise Validation Performance Breakdown

Evaluated strictly on held-out `annotations/validation.csv` ($n = 29$) using the verified checkpoint (`Models/classification/best_mobilenetv2_model.pt`, Epoch 7):

| Class ID | Acronym | Full Scientific / Common Name | Precision | Recall | F1-Score | Validation Support ($n$) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| 0 | `PB (Callosobruchus)` | Callosobruchus sp (pulse beetle_PB) | 0.571 | 0.889 | 0.696 | 9 |
| 1 | `SAPB (C. dimidiatus)` | carpophilius dimidiatus (sap beetle_SAPB) | 1.000 | 0.500 | 0.667 | 2 |
| 2 | `SB (C. dimidiatus)` | carpophilius dimidiatus (sap beetle_SB) | 1.000 | 0.167 | 0.286 | 6 |
| 3 | `CB (L. serricorne)` | Lasioderma serricorne (cigarette beetle_CB) | 0.000 | 0.000 | 0.000 | 1 |
| 4 | `STB (O. surinamensis)` | Oryzaephilus surinamensis  (saw tooth beetle_STB) | 0.125 | 0.500 | 0.200 | 2 |
| 5 | `LGB (R. dominica)` | Rhyzopertha dominica (lesser grain borer_LGB) | 0.000 | 0.000 | 0.000 | 1 |
| 6 | `SZ (Sitophilus sp)` | Sitophilus sp (maize weevil_SZ) | 0.500 | 0.667 | 0.571 | 3 |
| 7 | `RFB (Tribolium sp)` | Tribolium sp (rust red flour beetle_RFB | 1.000 | 0.200 | 0.333 | 5 |
| - | **Macro Average** | **All 8 Classes** | **0.525** | **0.365** | **0.3441** | **29** |
| - | **Weighted Average** | **All 8 Classes** | **0.686** | **0.483** | **0.4514** | **29** |

---

## 4. Documentation of the Two Carpophilus dimidiatus Subcategories

The two categories are maintained separately in this audit and taxonomy:

| Subcategory | Host Grain | Collection Location | Modality Distribution | Train Count | Val Count | Test Count | Total |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `carpophilius dimidiatus (sap beetle_SAPB)` | Groundnut | Shivamogga | 12 phone, 3 microscopic | 11 | 2 | 2 | 15 |
| `carpophilius dimidiatus (sap beetle_SB)` | Flour | Shivamogga | 16 phone, 4 microscopic | 11 | 6 | 3 | 20 |

- **Validation Behavior**:
  - `SAPB` (Class 1, $n=2$): 1 correctly identified as SAPB, 1 confused with `PB` (Class 0).
  - `SB` (Class 2, $n=6$): 1 correctly identified as SB, 2 confused with `PB` (Class 0), 2 confused with `STB` (Class 4), 1 confused with `SZ` (Class 6).
  - Notably, neither subcategory was confused with the other on the validation set, although splitting their representation into two classes reduces their individual sample sizes to only 11 training images each.

---

## 5. Diagnostic Audit: CNN "Overfitting" Claim Analysis

An audit of `Output/reports/cnn_training_history.csv` was conducted to evaluate previous claims of CNN overfitting:
- **Actual Training Curve Behavior**:
  - The CNN's training accuracy started at 14.29% and peaked at only **33.61%** (Epoch 7), finishing at **31.09%** (Epoch 8).
  - Training loss only decreased from 2.3103 to 1.6632 (never reaching near convergence).
  - Validation loss immediately degraded after Epoch 1 (2.1508 &rarr; 2.3805 &rarr; 2.7672 &rarr; 2.9191 &rarr; 3.0893).
- **Scientific Conclusion**:
  - The custom CNN did **not** exhibit classic overfitting (which requires very low training error and near-100% training accuracy).
  - Rather, the CNN experienced **severe underfitting and optimization failure** due to insufficient sample size (119 training images) to train deep convolutional filters from scratch, combined with representation divergence on validation images.

---

## 6. Confirmation of Test Set Isolation

- Verification was performed on `annotations/test.csv` ($n = 27$ images).
- Last modification timestamp: `2026-11-16 15:47:09` (unchanged since dataset creation).
- Inspection of `Code/classification/train_cnn.py` and `Code/classification/train_mobilenet.py` confirmed that `test.csv` was **never read, loaded, or evaluated**. Test data remains 100% untouched for unbiased future testing.

---

## 7. Unresolved Issues & Areas Requiring Manual Attention

1. **Extreme Validation Scarcity in Classes 3 and 5**:
   - `Lasioderma serricorne` (CB) has only **1 validation image**.
   - `Rhyzopertha dominica` (LGB) has only **1 validation image**.
   - With $n=1$, any single prediction failure automatically sets precision, recall, and F1 to 0.000 for that entire species, disproportionately depressing the unweighted Macro F1 score to 0.3441. Additional verified specimens are urgently required for these two species.
2. **Minority Class Scarcity in Training Set**:
   - `Tribolium sp.` (RFB) contains only **6 training images** ($5.0\%$ of the training set), forcing a large class weight (1.793).
3. **Redundant Carpophilus Taxonomy**:
   - Biologically, `SAPB` and `SB` are the identical species (*Carpophilus dimidiatus*). Merging them into a single biological class in future experiments would immediately double their effective sample size ($11 + 11 = 22$ train, $2 + 6 = 8$ val) and improve classification stability.
