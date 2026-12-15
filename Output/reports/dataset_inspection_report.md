# Dataset Inspection and Verification Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Generated Date**: 2026-11-16 14:49:09  
**Target Root**: `agri/`  
**Image Dataset Root**: `Original Images/Health card/`  
**Excel File**: `Excel/Insect_Dataset_Working_Template.xlsx`  

---

## 1. Executive Summary

| Metric | Value |
| :--- | :--- |
| **Total Images Discovered** | **181** |
| **Total Dataset Size on Disk** | **2022.96 MB (~1.98 GB)** |
| **Valid Readable Images** | **180** (99.4%) |
| **Corrupted Images** | **0** (0%) |
| **Unsupported Formats (CR3 Raw)** | **1** (IMG_7023.CR3) |
| **Phone Camera Modality** | **134** |
| **Microscopic Modality** | **46** |
| **Unknown / Ambiguous Modality** | **1** |

---

## 2. Folder-by-Folder Breakdown

| Species / Folder Name | Total Files | Phone | Microscopic | Unknown | Size (MB) | Formats |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `All species_Microscopic` | 33 | 0 | 33 | 0 | 411.55 | {'.tif': 33} |
| `Callosobruchus sp _PB` | 51 | 51 | 0 | 0 | 641.81 | {'.jpg': 51} |
| `Carpophilus dimidiatus _SAP B` | 12 | 12 | 0 | 0 | 133.23 | {'.jpg': 12} |
| `Carpophilus dimidiatus _SB` | 16 | 16 | 0 | 0 | 186.2 | {'.jpg': 16} |
| `Lasioderma serricorne _CB` | 7 | 7 | 0 | 0 | 69.03 | {'.jpg': 7} |
| `Oryzaephilus surinamensis _STB` | 13 | 13 | 0 | 0 | 148.93 | {'.jpg': 13} |
| `Pulse beetle_Callosobruchus` | 14 | 0 | 13 | 1 | 30.57 | {'.jpg': 13, '.cr3': 1} |
| `Rhyzopertha dominica _LGB` | 8 | 8 | 0 | 0 | 89.91 | {'.jpg': 8} |
| `Sitophilus sp _SZ` | 18 | 18 | 0 | 0 | 198.23 | {'.jpg': 18} |
| `Tribolium sp _RFB` | 9 | 9 | 0 | 0 | 113.5 | {'.jpg': 9} |

---

## 3. Image Dimensions and Characteristics

| Modality / Category | Typical Extensions | Typical Resolution (W x H) | File Size Range |
| :--- | :--- | :--- | :--- |
| **Microscopic Scans (`All species_Microscopic`)** | `.tif` | 2294 x 1809 | 11.4 MB - 13.2 MB |
| **Microscopic Photos (`Pulse beetle/microscope image`)** | `.jpg` | 1920 x 1080 | 0.8 MB - 1.0 MB |
| **Smartphone Camera (`IMG2026...`)** | `.jpg` | 3000 x 4000 to 4624 x 3468 | 9.3 MB - 17.5 MB |
| **Canon Camera RAW (`Pulse beetle`)** | `.CR3` | Canon Raw Data | 18.3 MB |

---

## 4. Excel Metadata Cross-Reference Findings

1. **Excel Structure**:
   - The Excel workbook consists of 3 sheets: `Original_Excel` (601 records), `Image_Index` (717 records), and `Reference_Summary` (8 species groups).
   - Columns in `Original_Excel`: `['SL.NO', 'SPECIES NAME(COMMON NAME_--)', 'GRAIN NAME', 'LOCATION', 'IMAGE NAME (PHONE IMAGE_jpg) ', 'IMAGE NAME (MICROSCOPIC IMAGE_jpg)', 'IMAGE NAME (MICROSCOPIC IMAGE_tif)']`.

2. **Specimen ID Abstraction vs. Raw Camera Names**:
   - The Excel sheets store systematic reference codes such as `PB_PI 1` (Pulse Beetle Phone Image 1), `SZ_MI 1` (Sitophilus Microscopic Image 1), etc.
   - The image files on disk are named according to camera hardware conventions (e.g. `IMG20261014115840.jpg` for phones, `Callosobruchus sp(PB) D.tif` for microscopic scans).
   - In `Image_Index`, the columns `actual_filename` and `relative_file_path` are currently blank with status `To verify`.

3. **Count Verification with `Reference_Summary`**:
   - Phone camera images on disk correspond closely with the phone counts documented in `Reference_Summary`:
     - `Callosobruchus sp _PB`: 51 phone images on disk == 51 in Excel Reference Summary.
     - `Lasioderma serricorne _CB`: 7 phone images on disk == 7 in Excel Reference Summary.
     - `Oryzaephilus surinamensis _STB`: 13 phone images on disk == 13 in Excel Reference Summary.
     - `Rhyzopertha dominica _LGB`: 8 phone images on disk == 8 in Excel Reference Summary.
     - `Sitophilus sp _SZ`: 18 phone images on disk == 18 in Excel Reference Summary.
     - `Pulse beetle_Callosobruchus/microscope image`: 13 images on disk == 13 microscopic images in Excel Reference Summary for PB.

---

## 5. Data Health and Integrity Status

- **Zero Corrupted Images**: All 180 standard images (`.tif` and `.jpg`) pass PIL integrity verification and have readable headers and dimensions.
- **Canon CR3 Raw Format**: `IMG_7023.CR3` (18.3 MB) is a raw camera file. Standard computer vision pipelines require either converting this to high-quality TIFF/JPEG or decoding it using `rawpy`.
- **Duplicate Naming Pattern**: Some phone images include Windows copy suffixes (e.g., `IMG20261014120449 - Copy.jpg`). These should be checked for exact binary duplicates before training to prevent data leakage between train/test splits.

---

## 6. Next Steps for Research Project

1. Map each raw camera filename to its corresponding Excel specimen index in `Image_Index`.
2. Verify duplicate image files (e.g., files containing `- Copy`).
3. Prepare a stratified dataset split (Train / Validation / Test) keeping specimen clusters together to avoid data leakage.
4. Establish preprocessing pipelines (resizing, normalization, data augmentation) for baseline CNN models.
