# Final YOLOv8n Held-Out Test Evaluation Results (4-Class Complete Subset)

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Evaluated Checkpoint**: [Runs/detect/yolo_7class_pilot/weights/best.pt](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_7class_pilot/weights/best.pt)  
**Evaluation Output Directory**: [Runs/detect/yolo_final_test_eval/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_final_test_eval/)  
**Date**: 2026-12-10  
**Scope**: **4-Class Complete-Subset Evaluation** (`12` completely annotated held-out test images, `27` ground-truth boxes) — **NOT** a full 7-class test evaluation.

---

## 1. Pre-Evaluation Re-Audit & Scope

- **Corrected Annotation Verified**: [dataset_yolo/labels/test/IMG20261014122502.txt](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/test/IMG20261014122502.txt) confirmed as `0 0.520221 0.565104 0.198121 0.202512` (`Callosobruchus sp / PB`).
- **Included (`12` Completely Annotated Images, `27` Boxes)**:
  - `0: PB` (`6` images, `6` boxes): `IMG20261014122502.jpg` (`1` phone) + `IMG_0003.jpg`, `IMG_0004.jpg`, `IMG_0006.jpg`, `IMG_0008.jpg`, `IMG_0013.jpg` (`5` microscopic)
  - `1: SB` (`3` images, `11` boxes): `IMG20261014122720.jpg` (`5`), `IMG20261014122758.jpg` (`1`), `IMG20261014122926.jpg` (`5`)
  - `3: STB` (`2` images, `8` boxes): `IMG20261014120609.jpg` (`4`), `IMG20261014120651.jpg` (`4`)
  - `6: RFB` (`1` image, `2` boxes): `IMG20261014123611.jpg` (`2`)
- **Excluded (`15` Images)**:
  - `13` partially annotated dense-cluster images (`7` `PB`, `3` `SZ`, `1` `LGB`, `1` `CB`, `1` `RFB`)
  - `2` unannotated `SAPB` images (`IMG20261014124722_01.jpg`, `IMG20261014124723.jpg`)
- **Important Limitation**: Because `CB` (`2`), `LGB` (`4`), and `SZ` (`5`) had only partially annotated cluster images in `test`, **they have `0` images in this clean subset and are not quantitatively evaluated on `test`**.

---

## 2. Final Evaluation Metrics (`12` Images, `27` Boxes, `4` Classes)

### 2.1 Overall Metrics (4-Class Complete Subset)

| Metric | Value |
| :--- | :---: |
| **Precision (`P`)** | **`0.9759`** |
| **Recall (`R`)** | **`0.9931`** |
| **mAP@0.50** | **`0.9950`** |
| **mAP@0.50:0.95** | **`0.7966`** |

### 2.2 Per-Class Metrics

| Pilot Class ID | Original Class ID | Class Name | Test Images | Test Boxes | Precision | Recall | mAP@0.50 | mAP@0.50:0.95 |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `Callosobruchus sp (pulse beetle_PB)` | `6` | `6` | `0.9331` | `1.0000` | `0.9950` | `0.8793` |
| `1` | `2` | `carpophilius dimidiatus (sap beetle_SB)` | `3` | `11` | `0.9841` | `1.0000` | `0.9950` | `0.7769` |
| `3` | `4` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | `2` | `8` | `0.9862` | `1.0000` | `0.9950` | `0.6100` |
| `6` | `7` | `Tribolium sp (rust red flour beetle_RFB)` | `1` | `2` | `1.0000` | `0.9725` | `0.9950` | `0.9203` |
| `2, 4, 5` | `3, 5, 6` | `CB`, `LGB`, `SZ` | `0` | `0` | *Not evaluated* | *Not evaluated* | *Not evaluated* | *Not evaluated* |

---

## 3. Saved Evaluation Artifacts

All plots, confusion matrices, metrics, and prediction visualizations are saved under [Runs/detect/yolo_final_test_eval/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_final_test_eval/):
- [final_test_metrics.json](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_final_test_eval/final_test_metrics.json)
- [confusion_matrix.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_final_test_eval/confusion_matrix.png) & [confusion_matrix_normalized.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_final_test_eval/confusion_matrix_normalized.png)
- [BoxPR_curve.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_final_test_eval/BoxPR_curve.png) & [BoxF1_curve.png](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_final_test_eval/BoxF1_curve.png)
- [predictions/](file:///c:/Users/Renuka/Desktop/agri/Runs/detect/yolo_final_test_eval/predictions/) (`12` predicted test images)
