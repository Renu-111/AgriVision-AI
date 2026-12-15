# YOLO Validation Set Annotation Preparation Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Project Root**: `C:\Users\Renuka\Desktop\agri`  
**Validation Images**: [dataset_yolo/images/val/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/images/val/) (`28` images)  
**Validation Labels Target**: [dataset_yolo/labels/val/](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/val/) (`0` labels currently)  
**Reference CSV**: [yolo_validation_image_species_reference.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_validation_image_species_reference.csv)  
**Prepared Date**: 2026-12-02  

---

## 1. Summary & Readiness

- **Total Validation Images Inspected**: **28** (`20` phone camera `.jpg`, `8` microscopic `.tif`/`.jpg`)
- **Verified Species Mappings**: **28 / 28** (`100%` verified against [splits_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/splits_manifest.csv) and [dataset_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/dataset_manifest.csv))
- **Uncertain or Missing Mappings**: **0**
- **Excluded Pending Verification**: **0** (all `28` images are cleared for manual bounding-box annotation)
- **8-Class Order Alignment**: Verified identical between [dataset_yolo/classes.txt](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/classes.txt) and [dataset_yolo/labels/val/classes.txt](file:///c:/Users/Renuka/Desktop/agri/dataset_yolo/labels/val/classes.txt)
- **Split Integrity**: Existing `train` annotations, `val` images, `test` split, and `specimen_group_id` assignments were left untouched. No automatic bounding boxes were created.

---

## 2. Exact 8-Class Order (`dataset_yolo/classes.txt`)

| YOLO Class ID | Exact LabelImg Class Label | Scientific Species Name | Common Name | `val` Images |
| :---: | :--- | :--- | :--- | :---: |
| `0` | `Callosobruchus sp (pulse beetle_PB)` | *Callosobruchus* sp. | Pulse beetle (`PB`) | 9 (`8` phone, `1` micro) |
| `1` | `carpophilius dimidiatus (sap beetle_SAPB)` | *Carpophilus dimidiatus* | Sap beetle (`SAPB`) | 2 (`2` phone) |
| `2` | `carpophilius dimidiatus (sap beetle_SB)` | *Carpophilus dimidiatus* | Sap beetle (`SB`) | 5 (`2` phone, `3` micro) |
| `3` | `Lasioderma serricorne (cigarette beetle_CB)` | *Lasioderma serricorne* | Cigarette beetle (`CB`) | 1 (`1` phone) |
| `4` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | *Oryzaephilus surinamensis* | Sawtoothed grain beetle (`STB`) | 2 (`2` phone) |
| `5` | `Rhyzopertha dominica (lesser grain borer_LGB)` | *Rhyzopertha dominica* | Lesser grain borer (`LGB`) | 1 (`1` phone) |
| `6` | `Sitophilus sp (maize weevil_SZ)` | *Sitophilus* sp. | Maize weevil (`SZ`) | 3 (`3` phone) |
| `7` | `Tribolium sp (rust red flour beetle_RFB)` | *Tribolium* sp. | Rust-red flour beetle (`RFB`) | 5 (`1` phone, `4` micro) |
| **Total** | — | — | — | **28** |

---

## 3. Exact LabelImg Command (Validation Split)

Run from `C:\Users\Renuka\Desktop\agri` in PowerShell or Command Prompt:

```powershell
labelImg dataset_yolo\images\val dataset_yolo\classes.txt dataset_yolo\labels\val
```

**LabelImg Checklist**:
1. Confirm the output format in the left toolbar is set to **`YOLO`** (not `PascalVOC`).
2. Confirm **`Change Save Dir`** points to `C:\Users\Renuka\Desktop\agri\dataset_yolo\labels\val\`.
3. Look up each filename in the table below (or [yolo_validation_image_species_reference.csv](file:///c:/Users/Renuka/Desktop/agri/Output/reports/yolo_validation_image_species_reference.csv)) and select the exact class label—do not guess visually.
4. Annotate **every clearly identifiable target insect** in the image; do not box detached legs, crushed fragments, or ambiguous debris.

---

## 4. Complete Validation Image Reference (`28` Images — All Cleared for Annotation)

| # | Image Filename | Scientific Species Name | Common Name | YOLO Class ID | Exact LabelImg Class Label | Specimen Group ID | Modality | Status |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| 1 | `Carpophilus dimidiatus(SB) DORSAL.tif` | *Carpophilus dimidiatus* | Sap beetle (SB) | `2` | `carpophilius dimidiatus (sap beetle_SB)` | `SB_micro_plate_01` | microscopic | `verified` |
| 2 | `Carpophilus dimidiatus(SB) S.tif` | *Carpophilus dimidiatus* | Sap beetle (SB) | `2` | `carpophilius dimidiatus (sap beetle_SB)` | `SB_micro_plate_01` | microscopic | `verified` |
| 3 | `Carpophilus dimidiatus(SB) V.tif` | *Carpophilus dimidiatus* | Sap beetle (SB) | `2` | `carpophilius dimidiatus (sap beetle_SB)` | `SB_micro_plate_01` | microscopic | `verified` |
| 4 | `IMG20261014115031.jpg` | *Rhyzopertha dominica* | Lesser grain borer (LGB) | `5` | `Rhyzopertha dominica (lesser grain borer_LGB)` | `IMG20261014115031` | phone | `verified` |
| 5 | `IMG20261014120118.jpg` | *Callosobruchus* sp. | Pulse beetle (PB) | `0` | `Callosobruchus sp (pulse beetle_PB)` | `PB_specimen_12` | phone | `verified` |
| 6 | `IMG20261014120209.jpg` | *Callosobruchus* sp. | Pulse beetle (PB) | `0` | `Callosobruchus sp (pulse beetle_PB)` | `IMG20261014120209` | phone | `verified` |
| 7 | `IMG20261014120530.jpg` | *Oryzaephilus surinamensis* | Sawtoothed grain beetle (STB) | `4` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | `IMG20261014120530` | phone | `verified` |
| 8 | `IMG20261014120615.jpg` | *Oryzaephilus surinamensis* | Sawtoothed grain beetle (STB) | `4` | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | `IMG20261014120615` | phone | `verified` |
| 9 | `IMG20261014121325.jpg` | *Lasioderma serricorne* | Cigarette beetle (CB) | `3` | `Lasioderma serricorne (cigarette beetle_CB)` | `IMG20261014121325` | phone | `verified` |
| 10 | `IMG20261014121929.jpg` | *Sitophilus* sp. | Maize weevil (SZ) | `6` | `Sitophilus sp (maize weevil_SZ)` | `IMG20261014121929` | phone | `verified` |
| 11 | `IMG20261014122058.jpg` | *Sitophilus* sp. | Maize weevil (SZ) | `6` | `Sitophilus sp (maize weevil_SZ)` | `IMG20261014122058` | phone | `verified` |
| 12 | `IMG20261014122136.jpg` | *Sitophilus* sp. | Maize weevil (SZ) | `6` | `Sitophilus sp (maize weevil_SZ)` | `IMG20261014122136` | phone | `verified` |
| 13 | `IMG20261014122322.jpg` | *Callosobruchus* sp. | Pulse beetle (PB) | `0` | `Callosobruchus sp (pulse beetle_PB)` | `IMG20261014122322` | phone | `verified` |
| 14 | `IMG20261014122659.jpg` | *Carpophilus dimidiatus* | Sap beetle (SB) | `2` | `carpophilius dimidiatus (sap beetle_SB)` | `IMG20261014122659` | phone | `verified` |
| 15 | `IMG20261014122738.jpg` | *Carpophilus dimidiatus* | Sap beetle (SB) | `2` | `carpophilius dimidiatus (sap beetle_SB)` | `IMG20261014122738` | phone | `verified` |
| 16 | `IMG20261014123532.jpg` | *Tribolium* sp. | Rust-red flour beetle (RFB) | `7` | `Tribolium sp (rust red flour beetle_RFB)` | `IMG20261014123532` | phone | `verified` |
| 17 | `IMG20261014123758.jpg` | *Callosobruchus* sp. | Pulse beetle (PB) | `0` | `Callosobruchus sp (pulse beetle_PB)` | `IMG20261014123758` | phone | `verified` |
| 18 | `IMG20261014123814.jpg` | *Callosobruchus* sp. | Pulse beetle (PB) | `0` | `Callosobruchus sp (pulse beetle_PB)` | `IMG20261014123814` | phone | `verified` |
| 19 | `IMG20261014123915.jpg` | *Callosobruchus* sp. | Pulse beetle (PB) | `0` | `Callosobruchus sp (pulse beetle_PB)` | `IMG20261014123915` | phone | `verified` |
| 20 | `IMG20261014124026.jpg` | *Callosobruchus* sp. | Pulse beetle (PB) | `0` | `Callosobruchus sp (pulse beetle_PB)` | `IMG20261014124026` | phone | `verified` |
| 21 | `IMG20261014124121.jpg` | *Callosobruchus* sp. | Pulse beetle (PB) | `0` | `Callosobruchus sp (pulse beetle_PB)` | `IMG20261014124121` | phone | `verified` |
| 22 | `IMG20261014124712.jpg` | *Carpophilus dimidiatus* | Sap beetle (SAPB) | `1` | `carpophilius dimidiatus (sap beetle_SAPB)` | `IMG20261014124712` | phone | `verified` |
| 23 | `IMG20261014124723_01.jpg` | *Carpophilus dimidiatus* | Sap beetle (SAPB) | `1` | `carpophilius dimidiatus (sap beetle_SAPB)` | `IMG20261014124723_01` | phone | `verified` |
| 24 | `IMG_0012.jpg` | *Callosobruchus* sp. | Pulse beetle (PB) | `0` | `Callosobruchus sp (pulse beetle_PB)` | `PB_specimen_12` | microscopic | `verified` |
| 25 | `Tribolium sp(RFB) D (2).tif` | *Tribolium* sp. | Rust-red flour beetle (RFB) | `7` | `Tribolium sp (rust red flour beetle_RFB)` | `RFB_micro_plate_01` | microscopic | `verified` |
| 26 | `Tribolium sp(RFB) D.tif` | *Tribolium* sp. | Rust-red flour beetle (RFB) | `7` | `Tribolium sp (rust red flour beetle_RFB)` | `RFB_micro_plate_01` | microscopic | `verified` |
| 27 | `Tribolium sp(RFB) S .tif` | *Tribolium* sp. | Rust-red flour beetle (RFB) | `7` | `Tribolium sp (rust red flour beetle_RFB)` | `RFB_micro_plate_01` | microscopic | `verified` |
| 28 | `Tribolium sp(RFB) V.tif` | *Tribolium* sp. | Rust-red flour beetle (RFB) | `7` | `Tribolium sp (rust red flour beetle_RFB)` | `RFB_micro_plate_01` | microscopic | `verified` |

---

## 5. Excluded Images Pending Verification

* **None (`0` images)** — all `28` validation images have `verified` species mappings in [splits_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/splits_manifest.csv) and [dataset_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/dataset_manifest.csv).
