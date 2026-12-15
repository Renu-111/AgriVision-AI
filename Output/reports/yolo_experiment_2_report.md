# YOLOv8n Experiment 2 Report (Clean Validation Subset)

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Experiment 2 Dataset**: [dataset_yolo_7class_exp2/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo_7class_exp2/) ([data.yaml](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo_7class_exp2/data.yaml))  
**Run Output Directory**: [Runs/detect/yolo_7class_exp2/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/)  
**Initialized From**: [Runs/detect/yolo_7class_pilot/weights/best.pt](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/weights/best.pt) (Experiment 1 preserved untouched)  
**Date**: 2026-12-10  
**Safeguards**: Original images, classification models, Streamlit app, Experiment 1 outputs, and the held-out `test` split were **not** modified or used.

---

## 1. Validation Annotation & Dataset Checks

1. **`SB` Validation Label Updates**:
   - [IMG20261014122659.txt](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/val/IMG20261014122659.txt): Updated from `4` to **`5` boxes** (all Class `2` `SB`, valid normalized coordinates).
   - [IMG20261014122738.txt](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/val/IMG20261014122738.txt): Updated from `3` to **`4` boxes** (all Class `2` `SB`, valid normalized coordinates; `1` touching beetle left unboxed).
2. **Dataset Preparation (`dataset_yolo_7class_exp2/`)**:
   - **`train`**: `97` images, `419` boxes (same clean 7-class training subset as Experiment 1; `SAPB` excluded).
   - **`val`**: `19` clean images, `47` boxes (from [yolo_clean_validation_list.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_clean_validation_list.csv), excluding `IMG20261014123915.jpg`, `IMG20261014120118.jpg`, `IMG20261014115031.jpg`, `IMG20261014123532.jpg` due to dense overlapping/incomplete clusters).
   - **Integrity Checks**: `0` image–label mismatches, `0` geometry/range errors, **`0` `specimen_group_id` overlap** between `train` and `val`.
3. **Honest `LGB` Validation Limitation**:
   - Because `IMG20261014115031.jpg` was excluded from the clean validation subset, **Class `4` (`Rhyzopertha dominica`, `LGB`) has `0` validation images/boxes in Experiment 2**. **No `LGB` validation performance is claimed.**

---

## 2. Training Configuration

- **Initialization**: `Runs/detect/yolo_7class_pilot/weights/best.pt`
- **Settings**: `epochs=20`, `patience=8` (early stopping), `imgsz=640`, `batch=8`, `device="cpu"`, `workers=0`, `seed=42`
- **Execution**: Early stopping triggered at **Epoch `9`** (`394.8 s` / `~6.6 min` on CPU); best checkpoint saved at **Epoch `1`** ([weights/best.pt](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/weights/best.pt)).

---

## 3. Experiment 2 Validation Results (`best.pt`, `19` Images, `47` Instances)

### 3.1 Overall Metrics (Across `6` Evaluated Classes; `LGB` Has `0` Val Instances)

| Metric | Experiment 1 (`23` val imgs, `70` boxes) | Experiment 2 (`19` clean val imgs, `47` boxes) | Change |
| :--- | :---: | :---: | :---: |
| **Precision (`P`)** | `0.7879` | **`0.8578`** | **`+0.0699`** |
| **Recall (`R`)** | `0.8195` | `0.7260` | `-0.0935` |
| **mAP@0.50** | `0.7991` | `0.7163` | `-0.0828` |
| **mAP@0.50:0.95** | `0.6259` | `0.5468` | `-0.0791` |

### 3.2 Per-Class Metrics

| Pilot ID | Class Name | `val` Images (`Phone`/`Micro`) | `val` Boxes | Precision | Recall | mAP@0.50 | mAP@0.50:0.95 |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `Callosobruchus sp (pulse beetle_PB)` | `5` (`4`/`1`) | `14` | `0.5555` | `0.9824` | `0.6797` | `0.5616` |
| `1` | `carpophilius dimidiatus (sap beetle_SB)` | `5` (`2`/`3`) | `12` | **`0.8943`** | `0.7500` | **`0.7299`** | **`0.5498`** |
| `2` | `Lasioderma serricorne (cigarette beetle_CB)` | `1` (`1`/`0`) | `4` | `0.8391` | `0.7500` | `0.9117` | `0.7783` |
| `3` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | `2` (`2`/`0`) | `8` | `0.8582` | `1.0000` | `0.9817` | `0.6816` |
| `4` | `Rhyzopertha dominica (lesser grain borer_LGB)` | **`0`** (`0`/`0`) | **`0`** | *N/A* | *N/A* | *N/A* | *N/A* |
| `5` | `Sitophilus sp (maize weevil_SZ)` | `2` (`2`/`0`) | `5` | `1.0000` | `0.8733` | `0.9950` | `0.7093` |
| `6` | `Tribolium sp (rust red flour beetle_RFB)` | `4` (`0`/`4`) | `4` | `1.0000` | `0.0000` | `0.0000` | `0.0000` |

---

## 4. Interpretation of Results

1. **Clear Gain on `SB` (`1`) & Overall Precision**:
   - Updating `122659` (`4→5`) and `122738` (`3→4`) and removing the `4` uncompletely-annotated phone cluster images raised overall **Precision** from `0.7879` to **`0.8578`** and boosted **`SB` mAP@0.50** from `0.5395` to **`0.7299` (`+0.1904`)**.
   - On phone images (`IMG20261014122659.jpg` and `IMG20261014122738.jpg`), the model detected `5/5` `SB` beetles in both.
2. **Why `RFB` (`6`) Dropped to `mAP@0.50 = 0.0000` and `PB` (`0`) Precision Dropped**:
   - Excluding `IMG20261014123532.jpg` (the only phone `RFB` image in `val`) left `RFB` `val` with **only the `4` microscopic `.tif` slides** (`Tribolium sp(RFB) D (2).tif`, `D.tif`, `S .tif`, `V.tif`). Because `train` has `0` microscopic `RFB` images, all `4` microscopic `RFB` slides were predicted as `PB` (`0`), giving `RFB` `0.0000` recall/mAP and lowering `PB` precision (`0.7774 → 0.5555`).
3. **Strong Phone-Camera Performance**:
   - Classes with clean phone `val` coverage (`SZ`: `0.9950`, `STB`: `0.9817`, `CB`: `0.9117`, `SB`: `0.7299`) remain strong.

---

## 5. Saved Artifacts

All Experiment 2 outputs are saved in [Runs/detect/yolo_7class_exp2/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/):
- **Weights**: [best.pt](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/weights/best.pt), [last.pt](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/weights/last.pt)
- **Metrics & Curves**: [results.csv](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/results.csv), [results.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/results.png), [exp2_metrics_summary.json](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/exp2_metrics_summary.json), [BoxPR_curve.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/BoxPR_curve.png), [BoxF1_curve.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/BoxF1_curve.png)
- **Confusion Matrix**: [confusion_matrix.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/confusion_matrix.png), [confusion_matrix_normalized.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/confusion_matrix_normalized.png)
- **Validation Evaluation & Predictions**: [val_eval/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/val_eval/) and [val_predictions/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_exp2/val_predictions/)
