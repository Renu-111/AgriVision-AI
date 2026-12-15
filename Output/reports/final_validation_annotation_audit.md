# Final Validation Annotation Audit Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Validation Images**: [dataset_yolo/images/val/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/images/val/) (`28` images)  
**Validation Labels**: [dataset_yolo/labels/val/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/val/) (`25` label files + `classes.txt`)  
**Species Reference**: [yolo_validation_image_species_reference.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_validation_image_species_reference.csv)  
**Audit Date**: 2026-12-02  
**Readiness Status**: **NOT YET READY FOR YOLOv8n TRAINING** (`3` missing `val` labels leave Class 1 `SAPB` with `0` validation boxes; `train` also still has `9` missing/empty labels)

---

## 1. Executive Summary

- **Validation Files Checked**: `28` images in `dataset_yolo/images/val/`, `25` `.txt` label files in `dataset_yolo/labels/val/`, `0` orphan labels, `0` empty label files, and **`3` missing label files**.
- **Format & Geometry Validity**: All **73 bounding boxes** across the `25` existing validation label files pass 100% of checks:
  - Exactly `5` values per line (`0` errors)
  - Valid integer class IDs `0–7` (`0` errors)
  - Normalized coordinates in `[0.0, 1.0]`, positive width/height, within image bounds (`0` errors)
  - `0` duplicate boxes (exact or `IoU > 0.90`)
- **Species Reference Alignment**: `25 / 25` annotated validation files match their exact `yolo_class_id` in [yolo_validation_image_species_reference.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_validation_image_species_reference.csv) (**0 mismatches**).
- **Specimen-Group Separation (`train` vs `val`)**: `92` unique `specimen_group_id`s in `train` and `22` unique `specimen_group_id`s in `val` have **`0` overlap** (zero data leakage).
- **Critical Gap**: Both `SAPB` validation images (`IMG20261014124712.jpg`, `IMG20261014124723_01.jpg`) and `1` `SZ` validation image (`IMG20261014122136.jpg`) are **missing `.txt` label files**, leaving **Class 1 (`SAPB`) with `0` validation boxes**.
- **Completeness Note**: Automated checks cannot prove that every visible insect in an image has been annotated; `5` annotated phone images with `<= 2` boxes are flagged for visual confirmation on the contact sheets.

---

## 2. Validation Per-Class Summary (`28` Images, `73` Boxes)

| Class ID | Exact Label (`classes.txt`) | Assigned `val` Images | Annotated `val` Images | Missing `val` Labels | Total `val` Boxes |
| :---: | :--- | :---: | :---: | :---: | :---: |
| `0` | `Callosobruchus sp (pulse beetle_PB)` | 9 | 9 | 0 | **25** |
| `1` | `carpophilius dimidiatus (sap beetle_SAPB)` | 2 | **0** | **2** | **0** |
| `2` | `carpophilius dimidiatus (sap beetle_SB)` | 5 | 5 | 0 | **10** |
| `3` | `Lasioderma serricorne (cigarette beetle_CB)` | 1 | 1 | 0 | **4** |
| `4` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | 2 | 2 | 0 | **8** |
| `5` | `Rhyzopertha dominica (lesser grain borer_LGB)` | 1 | 1 | 0 | **8** |
| `6` | `Sitophilus sp (maize weevil_SZ)` | 3 | 2 | **1** | **5** |
| `7` | `Tribolium sp (rust red flour beetle_RFB)` | 5 | 5 | 0 | **13** |
| **Total** | **8 Classes (`0–7`)** | **28** | **25** | **3** | **73** |

---

## 3. Missing, Empty & Flagged Validation Files

### 3.1 Missing Label Files (`3` images — Must Be Annotated)

| Filename | Expected Class ID & Label | Modality | Impact |
| :--- | :--- | :--- | :--- |
| `IMG20261014122136.jpg` | `6`: `Sitophilus sp (maize weevil_SZ)` | phone | Missing `.txt` label file (`0` boxes) |
| `IMG20261014124712.jpg` | `1`: `carpophilius dimidiatus (sap beetle_SAPB)` | phone | Missing `.txt` label file (`0` boxes; leaves Class 1 with `0` val boxes) |
| `IMG20261014124723_01.jpg` | `1`: `carpophilius dimidiatus (sap beetle_SAPB)` | phone | Missing `.txt` label file (`0` boxes; leaves Class 1 with `0` val boxes) |

### 3.2 Phone Images with `<= 2` Boxes (`5` images — Verify Visually)

- `IMG20261014121929.jpg` (`6: SZ`, phone): `1` box
- `IMG20261014122322.jpg` (`0: PB`, phone): `1` box
- `IMG20261014123758.jpg` (`0: PB`, phone): `2` boxes
- `IMG20261014124026.jpg` (`0: PB`, phone): `1` box
- `IMG20261014124121.jpg` (`0: PB`, phone): `1` box

*(The `8` microscopic validation images—`3` `SB`, `1` `PB`, `4` `RFB`—contain `1` specimen per slide and legitimately have `1` box each.)*

---

## 4. Visual Contact Sheets (Bounding Boxes Overlaid)

- **All 28 Validation Images**: [contact_sheet_val_all.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_val_all.jpg)
- **Flagged Validation Images (`8` images — `3` missing labels + `5` phone images with `<= 2` boxes)**: [contact_sheet_val_flagged.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_val_flagged.jpg)

---

## 5. Readiness Assessment for YOLOv8n Training

### **Status: NOT YET READY for YOLOv8n Training**

1. **Validation Split (`val`)**: `25 / 28` images are cleanly annotated (`73` valid boxes, `0` format/class errors, `0` specimen-group leakage), but the **`3` missing label files** (`IMG20261014122136.jpg`, `IMG20261014124712.jpg`, `IMG20261014124723_01.jpg`) must be annotated first so Class `1` (`SAPB`) is represented in validation. Also visually confirm the `5` low-box phone images on [contact_sheet_val_flagged.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_val_flagged.jpg).
2. **Training Split (`train`)**: Currently still has `110` images with **`7` missing label files and `2` empty label files** (`423` boxes total, with Class `1` `SAPB` having only `4` boxes). Complete or exclude those `9` incomplete `train` images before launching YOLOv8n training.
3. **Held-Out Test Split (`test`)**: Left completely untouched (`27` images) for final post-training evaluation.
