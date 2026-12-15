# Image Dataset Deduplication and Leakage Audit Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Generated Date**: 2026-11-16 15:09:45  
**Dataset Scanned**: `Original Images/Health card/`  
**Workspace Root**: `agri/`  

---

## 1. Deduplication Summary

| Metric | Count | Details |
| :--- | :---: | :--- |
| **Total Images on Disk** | **181** | Full physical image count in `Original Images/Health card/` |
| **Identical Duplicate Groups** | **5** | Sets of images sharing identical binary content (MD5/SHA-256) |
| **Redundant Duplicate Files** | **5** | Extra copies created via Windows copy/paste operations |
| **Truly Unique Images** | **176** | Clean, distinct image count available for AI modeling |
| **Cross-Folder Label Conflicts** | **0** | **None detected**. All duplicates belong strictly to the same species folder. |

---

## 2. Identified Duplicate Groups

The following image pairs share identical binary cryptographic hashes:

### Group `DUP_01` (MD5: `908335952eff285a9cc27a23f2e84003`)
- **Species Folder**: `Callosobruchus sp _PB`
- **File Size**: 13.88 MB (14559424 bytes)
- **Files in this group**:
  - `IMG20261014120045 (1).jpg` &rarr; **Redundant Copy (Exclude)**
  - `IMG20261014120045.jpg` &rarr; **Canonical Original (Keep)**

### Group `DUP_02` (MD5: `28b8eb2bb31dedf1fa1fccc4029cc425`)
- **Species Folder**: `Oryzaephilus surinamensis _STB`
- **File Size**: 10.29 MB (10793312 bytes)
- **Files in this group**:
  - `IMG20261014120449 - Copy.jpg` &rarr; **Redundant Copy (Exclude)**
  - `IMG20261014120449.jpg` &rarr; **Canonical Original (Keep)**

### Group `DUP_03` (MD5: `5675df8241fdc1a0ba2b8004838913ce`)
- **Species Folder**: `Oryzaephilus surinamensis _STB`
- **File Size**: 10.22 MB (10720773 bytes)
- **Files in this group**:
  - `IMG20261014120530 - Copy.jpg` &rarr; **Redundant Copy (Exclude)**
  - `IMG20261014120530.jpg` &rarr; **Canonical Original (Keep)**

### Group `DUP_04` (MD5: `cfabece370377239cf3ba383a893aef2`)
- **Species Folder**: `Oryzaephilus surinamensis _STB`
- **File Size**: 12.89 MB (13519957 bytes)
- **Files in this group**:
  - `IMG20261014120657 - Copy.jpg` &rarr; **Redundant Copy (Exclude)**
  - `IMG20261014120657.jpg` &rarr; **Canonical Original (Keep)**

### Group `DUP_05` (MD5: `185c01af4fbc291926bf8994b70e49b7`)
- **Species Folder**: `Sitophilus sp _SZ`
- **File Size**: 8.75 MB (9179585 bytes)
- **Files in this group**:
  - `IMG20261014121658 - Copy.jpg` &rarr; **Redundant Copy (Exclude)**
  - `IMG20261014121658.jpg` &rarr; **Canonical Original (Keep)**

---

## 3. Why Deduplication is Critical for AI Training (Data Leakage)

In supervised machine learning, **data leakage** occurs when information from the test dataset is accidentally exposed to the model during training.
- If `IMG20261014120449.jpg` is in the **Train Set** and its identical copy `IMG20261014120449 - Copy.jpg` is placed in the **Test Set**, the neural network will merely memorize the image rather than learning generalizable biological features.
- This creates artificially inflated test accuracy that fails in real-world deployment.

### Recommended Research Policy:
1. **Never delete or modify original files**: Keep `Original Images/` unchanged in accordance with research protocol.
2. **Exclude redundant copies via Manifest**: When generating `annotations/dataset_manifest.csv` and splitting into Train/Val/Test sets, filter for `recommended_action == 'keep_for_training'`.
3. This guarantees exactly **176 clean, non-leaking images** for model training and evaluation.

---

## 4. Next Step
Proceed to **`Code/create_label_manifest.py`** to build the verified dataset manifest combining unique images with taxonomic metadata from Excel.
