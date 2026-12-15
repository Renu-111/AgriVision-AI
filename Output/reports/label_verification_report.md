# Label Verification and Taxonomy Audit Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Source Manifest**: `annotations/dataset_manifest.csv`  
**Report Directory**: `Output/reports/`  

---

## 1. Executive Label & Modality Audit

| Audit Item | Status | Count | Details |
| :--- | :---: | :---: | :--- |
| **Total Images in Manifest** | **PASS** | **181** | Matches physical image dataset |
| **Missing Species Labels** | **PASS** | **0** | No unlabelled or missing records |
| **Unrecognized Species Labels** | **PASS** | **0** | All species match verified Excel taxonomy |
| **Verified Image Records** | **PASS** | **175** | Ready for training/evaluation splits |
| **Records Requiring Manual Review** | **FLAGGED** | **6** | 5 duplicate copies + 1 Canon CR3 raw format |
| **Unknown Modality Images** | **FLAGGED** | **1** | `IMG_7023.CR3` (Canon Raw format) |
---
## 2. Species-Wise Inventory

| Common Name | Scientific Name | Associated Grain | Verified Images | Review Required | Phone | Microscopic | Total |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Pulse beetle | *Callosobruchus sp.* | horse grain | 70 | 2 | 51 | 20 | **72** |
| Sap beetle (SB) | *Carpophilus dimidiatus* | flour | 20 | 0 | 16 | 4 | **20** |
| Saw-toothed grain beetle | *Oryzaephilus surinamensis* | rice | 16 | 3 | 13 | 6 | **19** |
| Maize weevil | *Sitophilus sp.* | maize | 17 | 1 | 18 | 0 | **18** |
| Sap beetle (SAPB) | *Carpophilus dimidiatus* | groundnut | 15 | 0 | 12 | 3 | **15** |
| Rust red flour beetle | *Tribolium sp.* | rave | 13 | 0 | 9 | 4 | **13** |
| Lesser grain borer | *Rhyzopertha dominica* | wheat | 12 | 0 | 8 | 4 | **12** |
| Cigarette beetle | *Lasioderma serricorne* | flour | 12 | 0 | 7 | 5 | **12** |

---

## 3. Species Versus Modality Summary

| species | microscopic | phone | unknown | Total |
| --- | --- | --- | --- | --- |
| Callosobruchus sp (pulse beetle_PB) | 20 | 51 | 1 | 72 |
| Lasioderma serricorne (cigarette beetle_CB) | 5 | 7 | 0 | 12 |
| Oryzaephilus surinamensis  (saw tooth beetle_STB) | 6 | 13 | 0 | 19 |
| Rhyzopertha dominica (lesser grain borer_LGB) | 4 | 8 | 0 | 12 |
| Sitophilus sp (maize weevil_SZ) | 0 | 18 | 0 | 18 |
| Tribolium sp (rust red flour beetle_RFB | 4 | 9 | 0 | 13 |
| carpophilius dimidiatus (sap beetle_SAPB) | 3 | 12 | 0 | 15 |
| carpophilius dimidiatus (sap beetle_SB) | 4 | 16 | 0 | 20 |
| Total | 46 | 134 | 1 | 181 |

---

## 4. In-Depth Examination: *Carpophilus dimidiatus* (SAPB vs SB)

Biologically, both categories represent the same insect species: **_Carpophilus dimidiatus_ (Fabricius)** (Coleoptera: Nitidulidae, commonly known as the corn sap beetle or dried fruit beetle). However, they were recorded as two separate entities in the research workbook.

### Detailed Comparison Table

| Feature / Attribute | `carpophilius dimidiatus (sap beetle_SAPB)` | `carpophilius dimidiatus (sap beetle_SB)` |
| :--- | :--- | :--- |
| **Abbreviation Code** | `SAPB` (Sap Beetle B) | `SB` (Sap Beetle) |
| **Host Grain / Substrate** | **`groundnut`** | **`flour`** |
| **Collection Location** | `SHIVAMOGGA` | `SHIVAMOGGA` |
| **Total Images on Disk** | **15 images** | **20 images** |
| **Phone Camera Images** | 12 images (`Carpophilus dimidiatus _SAP B/`) | 16 images (`Carpophilus dimidiatus _SB/`) |
| **Microscopic Plate Images** | 3 TIFFs (`(SAP B) D`, `(SAP B) S`, `(SAP B) V`) | 4 TIFFs (`(SB) DORSAL`, `(SB) S HEAD`, `(SB) S`, `(SB) V`) |
| **Excel Reference Summary Count** | 19 Phone / 24 Microscopic expected | 16 Phone / 20 Microscopic expected |

### Research and AI Modeling Implications (Why NOT to Auto-Merge):

1. **Substrate Visual Bias (Confounding Backgrounds)**:
   - In computer vision, neural networks can easily learn background shortcuts (e.g. associating peanut pods/groundnut grain textures with SAPB, and white flour powder with SB) rather than learning the insect's morphological features.
2. **Experimental Flexibility**:
   - **Scenario A (Substrate Classification)**: Evaluating whether the model can distinguish infestations across different stored products (groundnut vs flour).
   - **Scenario B (Species Classification - 7 Classes)**: If merged later into a single *Carpophilus dimidiatus* class, the training and testing sets **must be stratified across both substrates** so the model learns invariance to both groundnut and flour backgrounds.
3. **Preserving Ground-Truth Granularity**:
   - Keeping the categories distinct in the manifest preserves the original researcher's collection series (`SAPB` vs `SB`) without loss of scientific context.

---

## 5. Records Requiring Manual Verification (6 Records)

| Filename | Species | Modality | Status Reason | Recommended Handling |
| :--- | :--- | :---: | :--- | :--- |
| `IMG20261014120045 (1).jpg` | `Callosobruchus sp (PB)` | phone | `review_redundant_duplicate` | Exclude copy to prevent train/test data leakage |
| `IMG20261014120449 - Copy.jpg` | `Oryzaephilus surinamensis (STB)` | phone | `review_redundant_duplicate` | Exclude copy to prevent train/test data leakage |
| `IMG20261014120530 - Copy.jpg` | `Oryzaephilus surinamensis (STB)` | phone | `review_redundant_duplicate` | Exclude copy to prevent train/test data leakage |
| `IMG20261014120657 - Copy.jpg` | `Oryzaephilus surinamensis (STB)` | phone | `review_redundant_duplicate` | Exclude copy to prevent train/test data leakage |
| `IMG20261014121658 - Copy.jpg` | `Sitophilus sp (SZ)` | phone | `review_redundant_duplicate` | Exclude copy to prevent train/test data leakage |
| `IMG_7023.CR3` | `Callosobruchus sp (PB)` | unknown | `review_unsupported_raw_format` | Convert Canon RAW to TIFF/JPG or exclude |
