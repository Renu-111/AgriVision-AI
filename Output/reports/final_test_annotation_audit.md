# Final Held-Out Test Annotation Audit Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Test Images**: [dataset_yolo/images/test/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/images/test/) (`27` images)  
**Test Labels**: [dataset_yolo/labels/test/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/test/) (`25` `.txt` label files + `classes.txt`)  
**Visual Contact Sheet**: [contact_sheet_test_annotated.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_test_annotated.jpg)  
**Audit Date**: 2026-12-10  
**Status**: **ACTION REQUIRED BEFORE FINAL EVALUATION** (`1` wrong-class label found in `IMG20261014122502.txt`; `13` partial-box cluster images identified; `2` `SAPB` images unannotated/excluded)

---

## 1. Executive Summary & Counts

| Metric | Count | Notes |
| :--- | :---: | :--- |
| **Total Test Images** | **`27`** | `22` phone `.jpg`, `5` microscopic `.jpg` |
| **Images With `.txt` Label Files** | **`25`** | `103` total bounding boxes |
| **Missing Label Files** | **`2`** | `IMG20261014124722_01.jpg`, `IMG20261014124723.jpg` (both `1: SAPB`, excluded from 7-class model) |
| **Empty Label Files (`0` boxes)** | **`0`** | None |
| **Orphan Label Files** | **`0`** | All `25` `.txt` files match test image stems |
| **YOLO Format & Geometry Errors** | **`0`** | All `103` boxes have `5` values, valid class IDs `0–7`, normalized `[0, 1]` coords, positive `w/h`, within bounds, `0` duplicates |
| **Species Mismatches vs. Metadata** | **`1`** | **`IMG20261014122502.txt`** is labeled class **`6` (`SZ`)** instead of verified class **`0` (`PB`)** |
| **Specimen-Group Separation** | **PASS (`0` leakage)** | `0` `specimen_group_id` overlap between `test` and `train`/`val` |

---

## 2. Per-Class Test Breakdown (8-Class `dataset_yolo/classes.txt`)

| Class ID | Exact Label (`classes.txt`) | Assigned `test` Images | Annotated `test` Images | Total Boxes | Included in 7-Class Model (`best.pt`)? |
| :---: | :--- | :---: | :---: | :---: | :---: |
| `0` | `Callosobruchus sp (pulse beetle_PB)` | `13` | `12` *(+ `1` mislabeled as `6`)* | `34` *(+ `1` in `122502`)* | **Yes** (`0 → 0`) |
| `1` | `carpophilius dimidiatus (sap beetle_SAPB)` | `2` | `0` (`2` missing) | `0` | **No (Excluded)** |
| `2` | `carpophilius dimidiatus (sap beetle_SB)` | `3` | `3` | `11` | **Yes** (`2 → 1`) |
| `3` | `Lasioderma serricorne (cigarette beetle_CB)` | `1` | `1` | `9` | **Yes** (`3 → 2`) |
| `4` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | `2` | `2` | `8` | **Yes** (`4 → 3`) |
| `5` | `Rhyzopertha dominica (lesser grain borer_LGB)` | `1` | `1` | `12` | **Yes** (`5 → 4`) |
| `6` | `Sitophilus sp (maize weevil_SZ)` | `3` | `3` *(+ `1` false `122502`)* | `8` *(+ `1` false)* | **Yes** (`6 → 5`) |
| `7` | `Tribolium sp (rust red flour beetle_RFB)` | `2` | `2` | `19` | **Yes** (`7 → 6`) |
| **Total** | **8 Classes** | **`27`** | **`25`** | **`103`** | — |

---

## 3. Critical Findings Requiring Confirmation Before Final Evaluation

### 3.1 Wrong Species Label (`1` File — Must Fix)
- **File**: [dataset_yolo/labels/test/IMG20261014122502.txt](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/test/IMG20261014122502.txt)
- **Current Label**: `6` (`Sitophilus sp (maize weevil_SZ)`)
- **Verified Metadata** ([splits_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/splits_manifest.csv), `Original Images/Health card/Callosobruchus sp _PB/IMG20261014122502.jpg`): **`0`** (`Callosobruchus sp (pulse beetle_PB)`).
- **Action Needed**: Change class ID `6` → `0` in `IMG20261014122502.txt` (not modified automatically per read-only audit rules).

### 3.2 Intentionally Unannotated `SAPB` Images (`2` Files — Excluded)
- `IMG20261014124722_01.jpg` and `IMG20261014124723.jpg` (`1: SAPB`) have no `.txt` files and are excluded from the 7-class evaluation (`Runs/detect/yolo_7class_pilot/weights/best.pt`).

### 3.3 Completely Annotated vs. Partially Annotated Test Images
Visual inspection of [contact_sheet_test_annotated.jpg](file:///c:/Users/Renuka/Desktop/agri/Output/reports/audit_contact_sheets/contact_sheet_test_annotated.jpg) shows:

- **Completely Annotated (`11` images + `122502.jpg` once fixed = `12` images)**:
  - `IMG20261014120609.jpg` (`STB`, `4` boxes), `IMG20261014120651.jpg` (`STB`, `4` boxes)
  - `IMG20261014122720.jpg` (`SB`, `5` boxes), `IMG20261014122758.jpg` (`SB`, `1` box), `IMG20261014122926.jpg` (`SB`, `5` boxes)
  - `IMG20261014123611.jpg` (`RFB`, `2` boxes)
  - `IMG_0003.jpg`, `IMG_0004.jpg`, `IMG_0006.jpg`, `IMG_0008.jpg`, `IMG_0013.jpg` (`PB` microscopic, `1` box each)
  - `IMG20261014122502.jpg` (`PB`, `1` box — after fixing class ID `6 → 0`)
- **Partially Annotated Dense-Cluster / Multi-Insect Images (`13` images)**:
  - `PB` (`7` images): `IMG20261014115902.jpg` (`1`), `115909` (`9`), `120014` (`6`), `120022` (`6`), `120141` (`5`), `124202` (`1`), `124208` (`2`)
  - `SZ` (`3` images): `IMG20261014121710.jpg` (`2`), `121737` (`3`), `121829` (`3`)
  - `LGB` (`1` image): `IMG20261014115530.jpg` (`12` boxes on `~20+` beetles)
  - `CB` (`1` image): `IMG20261014121001.jpg` (`9` boxes on `~25` beetles)
  - `RFB` (`1` image): `IMG20261014123346.jpg` (`17` boxes on `~22` beetles)

---

## 4. Next Step Before Final Evaluation

1. Confirm fixing `IMG20261014122502.txt` from class `6` to class `0`.
2. Confirm whether to run the final `Runs/detect/yolo_7class_pilot/weights/best.pt` evaluation on:
   - **Option A (Strict Clean Test Subset — `12` completely annotated images)**: Covers `PB`, `SB`, `STB`, `RFB` without precision penalties from unboxed cluster insects (`CB`, `LGB`, `SZ` excluded as incomplete).
   - **Option B (All `25` Annotated 7-Class Test Images)**: Evaluates all `7` classes, while reporting honestly that `13` cluster images have partial boxes (which will cause unboxed insects to count as false positives).
   - *(Or both reported side-by-side in `final_test_evaluation.md` for complete transparency!)*
