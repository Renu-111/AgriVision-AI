# Held-Out Test Split Audit & Final Evaluation Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Held-Out Test Directory**: [dataset_yolo/images/test/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/images/test/) & [dataset_yolo/labels/test/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/test/)  
**Audit Date**: 2026-12-10  
**Status**: **Quantitative Test Evaluation Blocked — `0 / 27` Test Images Have Bounding-Box Annotations**

---

## 1. Held-Out Test Data Audit

| Check | Result | Details |
| :--- | :---: | :--- |
| **Total Held-Out Test Images** | **`27`** | `22` phone `.jpg` + `5` microscopic `.jpg` (`IMG_0003, 0004, 0006, 0008, 0013`) |
| **YOLO `.txt` Label Files (`labels/test/`)** | **`0`** | Only `classes.txt` exists in `dataset_yolo/labels/test/` |
| **Missing Label Files** | **`27 / 27`** | `100%` of test images are unannotated |
| **Specimen-Group Separation** | **PASS (`0` leakage)** | Test `specimen_group_id`s are completely disjoint from `train` and `val` in [splits_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/splits_manifest.csv) |
| **Test Data Used in Training/Tuning** | **None (`0`)** | Held-out test split remained completely untouched across all experiments |

### 1.1 Held-Out Test Species Breakdown (From `splits_manifest.csv`)

| Original Class ID (`0–7`) | Species (`species_original`) | Phone Images | Microscopic Images | Total Test Images | Label `.txt` Files |
| :---: | :--- | :---: | :---: | :---: | :---: |
| `0` | `Callosobruchus sp (pulse beetle_PB)` | `8` | `5` | `13` | `0` |
| `1` | `carpophilius dimidiatus (sap beetle_SAPB)` | `2` | `0` | `2` | `0` |
| `2` | `carpophilius dimidiatus (sap beetle_SB)` | `3` | `0` | `3` | `0` |
| `3` | `Lasioderma serricorne (cigarette beetle_CB)` | `1` | `0` | `1` | `0` |
| `4` | `Oryzaephilus surinamensis  (saw tooth beetle_STB)` | `2` | `0` | `2` | `0` |
| `5` | `Rhyzopertha dominica (lesser grain borer_LGB)` | `1` | `0` | `1` | `0` |
| `6` | `Sitophilus sp (maize weevil_SZ)` | `3` | `0` | `3` | `0` |
| `7` | `Tribolium sp (rust red flour beetle_RFB)` | `2` | `0` | `2` | `0` |
| **Total** | **8 Classes** | **`22`** | **`5`** | **`27`** | **`0`** |

---

## 2. Final Test Evaluation Decision

- Because **`0 / 27` held-out test images have YOLO bounding-box annotations**, quantitative test metrics (`Precision`, `Recall`, `mAP@0.50`, `mAP@0.50:0.95`) **cannot be computed** without manually annotating the held-out test set first.
- In accordance with strict scientific integrity:
  - No synthetic or estimated test labels were created.
  - No held-out test performance numbers are claimed.
  - **To complete formal test-set benchmarking in the future**: Annotate the held-out `test` images in `dataset_yolo/labels/test/` (excluding `SAPB` if evaluating the 7-class model, or after collecting `SAPB` data for an 8-class model) and run a single evaluation pass with `Runs/detect/yolo_7class_pilot/weights/best.pt`.
