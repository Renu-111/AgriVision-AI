# Final YOLO Annotation Audit Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Dataset Root**: [dataset_yolo/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/)  
**Configuration**: [data.yaml](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/data.yaml) | [classes.txt](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/classes.txt)  
**Audit Date**: 2026-12-02  
**Overall Status**: **NOT READY FOR FINAL TRAINING** (Validation split is unannotated, `train` has 9 missing/empty labels and severe under-annotation in Class 1 `SAPB`, and `test` is unannotated)

---

## 1. Executive Summary

An exhaustive programmatic and metadata-cross-referenced audit was performed across `train`, `val`, and `test` in [dataset_yolo/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/) without modifying or deleting any images or annotations:

- **Format & Coordinate Validity**: All **423 bounding boxes** across the **101 non-empty label files** in `train` pass every YOLO syntax and geometry check (5 values per line, class IDs `0–7`, normalized coordinates in `[0, 1]`, positive width/height, within image bounds, `0` duplicate boxes, `0` invalid/orphan files).
- **8-Class Metadata Alignment**: All `101` non-empty `train` label files match their verified `yolo_class_id` (`0–7`) in [yolo_training_image_species_reference.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_training_image_species_reference.csv) with **0 class mismatches** and **0 uncertain species mappings**.
- **Specimen-Group Split Integrity**: All `165` images in `dataset_yolo` match [splits_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/splits_manifest.csv) across **136 unique `specimen_group_id` values** with **0 specimen-group leakage** between `train`, `val`, and `test`.
- **Critical Blockers Before Final Training**:
  1. **Validation Split (`val`) Unannotated (`0 / 28` label files)**: YOLO cannot compute validation mAP, precision/recall, or early stopping without `val` labels.
  2. **Held-Out Test Split (`test`) Unannotated (`0 / 27` label files)**: Cannot perform final unbiased evaluation until annotated (keep strictly held out from training/tuning).
  3. **Training Split (`train`) Gaps (`9 / 110` missing or empty)**: `7` images have no `.txt` label file and `2` images have empty `.txt` files (`0` boxes). In particular, **Class 1 (`SAPB`)** has only **4 boxes total** in `train` (`3` microscopic + `1` phone box on `IMG20261014124641.jpg`, while `5` `SAPB` phone images have missing labels and `2` have empty labels).
  4. **Manual Completeness Verification Required**: Automated checks **cannot** prove that every visible insect in an image has been boxed. **20 phone images** in `train` have `<= 2` boxes and must be visually inspected using the generated contact sheets.

---

## 2. Split-Level Inventory & Counts

| Split | Images Directory | Labels Directory | Total Images | Images With Label Files | Images Without Label Files | Empty Label Files (`0` boxes) | Non-Empty Label Files | Total Bounding Boxes | Orphan Label Files | Invalid / Non-Standard Files |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`train`** | `dataset_yolo/images/train/` | `dataset_yolo/labels/train/` | **110** | **103** | **7** | **2** | **101** | **423** | 0 | 0 |
| **`val`** | `dataset_yolo/images/val/` | `dataset_yolo/labels/val/` | **28** | **0** | **28** | 0 | 0 | **0** | 0 | 0 |
| **`test`** | `dataset_yolo/images/test/` | `dataset_yolo/labels/test/` | **27** | **0** | **27** | 0 | 0 | **0** | 0 | 0 |
| **Total** | — | — | **165** | **103** | **62** | **2** | **101** | **423** | **0** | **0** |

*Note*: `classes.txt` is present in `labels/train/`, `labels/val/`, and `labels/test/` and preserves the exact 8-class order (`0` to `7`). No other non-image or non-label files exist.

---

## 3. Bounding Boxes & Image Counts per Class (8-Class Order Preserved)

### 3.1 Annotated Counts (`train` split; `val` and `test` currently have `0` boxes)

| Class ID | Exact Label (`classes.txt`) | Total Boxes (`train`) | Images Containing Class (`train`) | Total Assigned `train` Images | Total Assigned `val` Images (Unannotated) | Total Assigned `test` Images (Unannotated) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `0` | `Callosobruchus sp (pulse beetle_PB)` | **141** | **42** | 44 | 9 | 13 |
| `1` | `carpophilius dimidiatus (sap beetle_SAPB)` | **4** | **4** | 11 | 2 | 2 |
| `2` | `carpophilius dimidiatus (sap beetle_SB)` | **47** | **11** | 11 | 5 | 3 |
| `3` | `Lasioderma serricorne (cigarette beetle_CB)` | **42** | **8** | 8 | 1 | 1 |
| `4` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | **28** | **10** | 10 | 2 | 2 |
| `5` | `Rhyzopertha dominica (lesser grain borer_LGB)` | **63** | **9** | 9 | 1 | 1 |
| `6` | `Sitophilus sp (maize weevil_SZ)` | **48** | **11** | 11 | 3 | 3 |
| `7` | `Tribolium sp (rust red flour beetle_RFB)` | **50** | **6** | 6 | 5 | 2 |
| **Total** | **8 Classes (`0–7`)** | **423** | **101** | **110** | **28** | **27** |

---

## 4. YOLO Format, Coordinate & Duplicate Validation

Every `.txt` label file (excluding `classes.txt`) was parsed line-by-line:

| Validation Check | Scope Checked | Result |
| :--- | :--- | :--- |
| Exactly 5 whitespace-separated values per line | 423 lines across 101 files | **PASS** (0 errors) |
| Valid integer class IDs in `0–7` | 423 lines | **PASS** (0 errors) |
| Normalized coordinates (`xc, yc, w, h`) in `[0.0, 1.0]` | 423 lines | **PASS** (0 errors) |
| Positive bounding-box width and height (`w > 0, h > 0`) | 423 lines | **PASS** (0 errors) |
| Bounding boxes within image boundaries (`[0, 1]`) | 423 lines | **PASS** (0 out-of-bounds boxes) |
| Matching image and label filenames (stem match) | 165 images, 103 labels | **PASS** (0 orphan labels; 62 images missing labels) |
| Duplicate annotations (exact line or `IoU > 0.90` overlap) | 101 non-empty files | **PASS** (0 exact duplicates, 0 high-IoU duplicates) |
| Empty label files (`0` lines) | 103 label files | **2 FOUND** (both in `train`, Class `1` `SAPB`) |

---

## 5. Specimen-Group Split Separation & Metadata Alignment

1. **Manifest Alignment**: All `165` images in `dataset_yolo/images/{train,val,test}/` match their assigned split in [splits_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/splits_manifest.csv) (**0 split mismatches**).
2. **Zero Data Leakage**: Across all `136` unique `specimen_group_id` values present in `dataset_yolo/`, **0 specimen groups** span more than one split.
3. **Species Label Consistency**:
   - All `101` non-empty `train` label files match `yolo_class_id` in [yolo_training_image_species_reference.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_training_image_species_reference.csv) (**0 mismatches**).
   - No images in `dataset_yolo` have uncertain or unverified species mappings (`mapping_status == verified` for all 110 `train` images).
   - *Note*: The `5` redundant duplicate images and `1` `.CR3` raw file listed in [manual_verification_required.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/manual_verification_required.csv) are properly excluded from `dataset_yolo`.

---

## 6. Incomplete Annotations & Flagged Images for Manual Review

> **Important Limitation**: Automated checks can verify bounding-box syntax, class IDs, and overlaps, **but cannot prove that every visible insect on a health card or grain sample has been annotated.** The images below are flagged for mandatory manual review (and exclusion from active training until completed).

### 6.1 Missing & Empty Label Files in `train` (`9` images — Exclude Until Annotated)

| Filename | Assigned Class ID & Label | Modality | Issue |
| :--- | :--- | :--- | :--- |
| `IMG20261014115840.jpg` | `0`: `Callosobruchus sp (pulse beetle_PB)` | phone | Missing `.txt` label file (`0` boxes) |
| `IMG20261014124210.jpg` | `0`: `Callosobruchus sp (pulse beetle_PB)` | phone | Missing `.txt` label file (`0` boxes) |
| `IMG20261014124448.jpg` | `1`: `carpophilius dimidiatus (sap beetle_SAPB)` | phone | Missing `.txt` label file (`0` boxes) |
| `IMG20261014124452.jpg` | `1`: `carpophilius dimidiatus (sap beetle_SAPB)` | phone | **Empty `.txt` label file** (`0` boxes) |
| `IMG20261014124505.jpg` | `1`: `carpophilius dimidiatus (sap beetle_SAPB)` | phone | **Empty `.txt` label file** (`0` boxes) |
| `IMG20261014124513.jpg` | `1`: `carpophilius dimidiatus (sap beetle_SAPB)` | phone | Missing `.txt` label file (`0` boxes) |
| `IMG20261014124544.jpg` | `1`: `carpophilius dimidiatus (sap beetle_SAPB)` | phone | Missing `.txt` label file (`0` boxes) |
| `IMG20261014124613.jpg` | `1`: `carpophilius dimidiatus (sap beetle_SAPB)` | phone | Missing `.txt` label file (`0` boxes) |
| `IMG20261014124722.jpg` | `1`: `carpophilius dimidiatus (sap beetle_SAPB)` | phone | Missing `.txt` label file (`0` boxes) |

### 6.2 Phone Images with `<= 2` Boxes (`20` images — Verify Completeness Visually)

Phone health-card images typically contain multiple insects; any phone image with only `1–2` boxes should be visually checked to confirm no insects were missed:

- **Class 0 (`PB`) — 11 images**: `IMG20261014122236.jpg` (1), `IMG20261014122242.jpg` (1), `IMG20261014122336.jpg` (1), `IMG20261014122342.jpg` (1), `IMG20261014122428.jpg` (1), `IMG20261014122440.jpg` (1), `IMG20261014122450.jpg` (1), `IMG20261014124037.jpg` (1), `IMG20261014123850.jpg` (2), `IMG20261014124111.jpg` (2), `IMG20261014124207.jpg` (2)
- **Class 1 (`SAPB`) — 1 image**: `IMG20261014124641.jpg` (1 box — **high likelihood of incomplete annotation**, as `SAPB` cards contain many beetles)
- **Class 2 (`SB`) — 1 image**: `IMG20261014122827.jpg` (1)
- **Class 6 (`SZ`) — 6 images**: `IMG20261014121854.jpg` (1), `IMG20261014121913.jpg` (1), `IMG20261014122416.jpg` (1), `IMG20261014121715.jpg` (2), `IMG20261014121746.jpg` (2), `IMG20261014121818.jpg` (2)
- **Class 7 (`RFB`) — 1 image**: `IMG20261014123625.jpg` (2)

*(Note: All `23` microscopic `.tif` images in `train` contain `1` specimen per slide and therefore legitimately have `1` box each.)*

---

## 7. Visual Contact Sheets (Bounding Boxes Overlaid)

Visual contact sheets have been generated in [Output/reports/audit_contact_sheets/](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/) for manual inspection:

- **Priority Flagged Review Sheet (29 images — missing/empty labels & phone images with <= 2 boxes)**:  
  [contact_sheet_flagged_review.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_flagged_review.jpg)
- **Per-Class `train` Contact Sheets (All 110 `train` images)**:
  - Class 0 (`PB`, 44 images): [contact_sheet_train_class_0_PB.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_train_class_0_PB.jpg)
  - Class 1 (`SAPB`, 11 images): [contact_sheet_train_class_1_SAPB.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_train_class_1_SAPB.jpg)
  - Class 2 (`SB`, 11 images): [contact_sheet_train_class_2_SB.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_train_class_2_SB.jpg)
  - Class 3 (`CB`, 8 images): [contact_sheet_train_class_3_CB.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_train_class_3_CB.jpg)
  - Class 4 (`STB`, 10 images): [contact_sheet_train_class_4_STB.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_train_class_4_STB.jpg)
  - Class 5 (`LGB`, 9 images): [contact_sheet_train_class_5_LGB.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_train_class_5_LGB.jpg)
  - Class 6 (`SZ`, 11 images): [contact_sheet_train_class_6_SZ.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_train_class_6_SZ.jpg)
  - Class 7 (`RFB`, 6 images): [contact_sheet_train_class_7_RFB.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_train_class_7_RFB.jpg)

---

## 8. Final Recommendation

### **Recommendation: DO NOT START FINAL TRAINING YET — More Annotation Needed**

1. **Annotate the `val` split (`28` images)**: Required before any YOLO training run so validation metrics (`mAP@0.5`, `mAP@0.5:0.95`, precision, recall) and best-checkpoint selection work properly.
2. **Complete Class 1 (`SAPB`) and remaining `train` gaps (`9` images)**:
   - Finish annotating the `7` missing-label images (`5` `SAPB`, `2` `PB`) and the `2` empty-label `SAPB` images (`IMG20261014124452.jpg`, `IMG20261014124505.jpg`).
   - Review `IMG20261014124641.jpg` (`SAPB`, currently `1` box) and the other `19` low-box phone images in [contact_sheet_flagged_review.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_flagged_review.jpg) to ensure all clearly identifiable target insects are boxed.
   - Any image left incomplete must be excluded from the active training manifest rather than trained on with missing boxes (which penalizes recall by treating unboxed insects as background).
3. **Annotate the `test` split (`27` images) for final evaluation only**: Keep `test` strictly held out from training and hyperparameter tuning.
4. **Re-run this audit** once `val` and the remaining `train` images are annotated, then proceed to final YOLO training.
