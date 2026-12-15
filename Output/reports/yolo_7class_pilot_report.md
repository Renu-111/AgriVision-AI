# Preliminary 7-Class YOLOv8n Pilot Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Pilot Dataset**: [dataset_yolo_7class_pilot/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo_7class_pilot/) ([data.yaml](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo_7class_pilot/data.yaml) | [classes.txt](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo_7class_pilot/classes.txt))  
**Run Output Directory**: [Runs/detect/yolo_7class_pilot/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/)  
**Date**: 2026-12-02  
**Status**: **Preliminary Baseline Complete** (Diagnostic 7-class experiment; **not** final scientific validation)

---

## 1. Scope & Safeguards

- **Original Dataset Untouched**: [dataset_yolo/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/), original images, original annotations, classification models, and the Streamlit application were **not** modified.
- **Held-Out Test Set Untouched**: `test` images were **not** used for training, validation, or hyperparameter tuning.
- **Class 1 (`SAPB`) Excluded**: `carpophilius dimidiatus (sap beetle_SAPB)` was excluded from this pilot (`4` train boxes, `0` val boxes). **This model has no `SAPB` detection capability.**
- **Exclusions Applied**: All `12` intentionally unannotated images from [yolo_excluded_images.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_excluded_images.csv) and `3` incomplete-cluster images from [remaining_annotation_tasks.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/remaining_annotation_tasks.csv) (`IMG20261014124641.jpg`, `IMG20261014123758.jpg`, `IMG20261014124121.jpg`), plus `3` microscopic `SAPB` images, were excluded.

---

## 2. Dataset Preparation & Verification

### 2.1 Class Remapping Table

| Pilot ID (`0–6`) | Original ID (`0–7`) | Exact Class Label (`classes.txt`) | `train` (`imgs` / `boxes`) | `val` (`imgs` / `boxes`) |
| :---: | :---: | :--- | :---: | :---: |
| `0` | `0` | `Callosobruchus sp (pulse beetle_PB)` | `42` / `141` | `7` / `22` |
| `1` | `2` | `carpophilius dimidiatus (sap beetle_SB)` | `11` / `47` | `5` / `10` |
| `2` | `3` | `Lasioderma serricorne (cigarette beetle_CB)` | `8` / `42` | `1` / `4` |
| `3` | `4` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | `10` / `28` | `2` / `8` |
| `4` | `5` | `Rhyzopertha dominica (lesser grain borer_LGB)` | `9` / `63` | `1` / `8` |
| `5` | `6` | `Sitophilus sp (maize weevil_SZ)` | `11` / `48` | `2` / `5` |
| `6` | `7` | `Tribolium sp (rust red flour beetle_RFB)` | `6` / `50` | `5` / `13` |
| **Total** | — | **7 Classes** | **`97` / `419`** | **`23` / `70`** |

### 2.2 Integrity Verification (Pre-Training)
- **Image–Label Matching**: `97/97` `train` and `23/23` `val` matched (`0` missing, `0` orphan, `0` empty).
- **Geometry & Class Range**: `0` format errors, `0` out-of-bounds boxes, all class IDs in `0–6`.
- **Specimen-Group Separation**: `0` `specimen_group_id` overlap between `train` and `val`.

---

## 3. Training Configuration (CPU Transfer Learning)

- **Base Weights**: [yolov8n.pt](file:///c:/Users/Renuka/Desktop/agri/yolov8n.pt) (`3,012,213` parameters, `8.2 GFLOPs`, `349/355` layers transferred)
- **Device**: CPU (`12th Gen Intel Core i5-1235U`, `workers=0`)
- **Hyperparameters**: `epochs=30`, `patience=10` (early stopping), `imgsz=640`, `batch=8`, `optimizer=AdamW(lr=0.000909)`, `seed=42`
- **Training Duration**: `30` epochs completed in `1622.0 s` (`~27.0 min`); best validation checkpoint selected at **Epoch `28`** (`weights/best.pt`).

---

## 4. Validation Results (`best.pt`, `23` Images, `70` Instances)

### 4.1 Overall Metrics

| Metric | Value |
| :--- | :---: |
| **Precision (`P`)** | **`0.7879`** |
| **Recall (`R`)** | **`0.8195`** |
| **mAP@0.50** | **`0.7991`** |
| **mAP@0.50:0.95** | **`0.6259`** |

### 4.2 Per-Class Metrics

| Pilot ID | Class Name | Precision | Recall | mAP@0.50 | mAP@0.50:0.95 | `val` Instances |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `0` | `Callosobruchus sp (pulse beetle_PB)` | `0.7774` | `0.9524` | `0.8844` | `0.6954` | `22` |
| `1` | `carpophilius dimidiatus (sap beetle_SB)` | `0.6947` | `0.7000` | `0.5395` | `0.4451` | `10` |
| `2` | `Lasioderma serricorne (cigarette beetle_CB)` | `0.8030` | `0.7500` | `0.9117` | `0.8033` | `4` |
| `3` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | `0.9531` | `1.0000` | `0.9950` | `0.6983` | `8` |
| `4` | `Rhyzopertha dominica (lesser grain borer_LGB)` | `0.5342` | `0.7189` | `0.6143` | `0.4456` | `8` |
| `5` | `Sitophilus sp (maize weevil_SZ)` | `0.9876` | `1.0000` | `0.9950` | `0.8223` | `5` |
| `6` | `Tribolium sp (rust red flour beetle_RFB)` | `0.7654` | `0.6154` | `0.6537` | `0.4709` | `13` |

---

## 5. Saved Artifacts & Visual Outputs

All outputs are saved under [Runs/detect/yolo_7class_pilot/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/):
- **Checkpoints**: [best.pt](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/weights/best.pt), [last.pt](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/weights/last.pt)
- **Metrics & Curves**: [results.csv](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/results.csv), [results.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/results.png), [pilot_metrics_summary.json](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/pilot_metrics_summary.json), [BoxPR_curve.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/BoxPR_curve.png), [BoxF1_curve.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/BoxF1_curve.png)
- **Confusion Matrix**: [confusion_matrix.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/confusion_matrix.png), [confusion_matrix_normalized.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/confusion_matrix_normalized.png)
- **Validation Evaluation & Prediction Samples**: [val_eval/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/val_eval/) and [val_predictions/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/val_predictions/) (`23` annotated prediction images)

---

## 6. Key Observations & Next Steps

1. **Strong Baseline Pipeline**: `mAP@0.50 = 0.7991` (`mAP@0.50:0.95 = 0.6259`) across `7` classes with only `97` training images confirms that the clean annotation strategy works well.
2. **Modality / Small-Sample Weaknesses Observed**:
   - `STB` (`0.9950`), `SZ` (`0.9950`), `CB` (`0.9117`), and `PB` (`0.8844`) performed strongly on phone images.
   - `SB` (`0.5395`), `LGB` (`0.6143`), and `RFB` (`0.6537`) had lower `mAP@0.50` — notably, `RFB` microscopic `.tif` slides (`Tribolium sp(RFB) D.tif`, `S.tif`, `V.tif`, `D (2).tif`) were frequently misclassified as `LGB`/`CB`/`PB` because `RFB` had `0` microscopic `.tif` training examples (`train` `RFB` was `100%` phone images, while `val` `RFB` had `4` microscopic `.tif` images).
3. **Next Steps**:
   - Inspect [val_predictions/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/val_predictions/) and [confusion_matrix_normalized.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/confusion_matrix_normalized.png).
   - Decide whether to collect additional clean `SAPB` images for full 8-class training or merge `SAPB` + `SB` (*Carpophilus dimidiatus*) into a unified species class, and balance microscopic vs. phone modalities before final training and held-out `test` evaluation.
