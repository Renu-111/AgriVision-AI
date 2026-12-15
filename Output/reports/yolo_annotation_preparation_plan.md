# Experiment 4, Stage 2: Bounding-Box Annotation Preparation Plan for YOLO

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Research Stage**: Experiment 4 — Bounding-Box Annotation Preparation & Dataset Organization  
**Execution Date**: 2026-11-16 17:20:00  
**Candidate Manifest**: `annotations/yolo_candidate_manifest.csv` (175 verified records)  
**Report Location**: `Output/reports/yolo_annotation_preparation_plan.md`  

---

## 1. Executive Summary & Inventory Audit

Following the dataset audit (`Output/reports/object_detection_dataset_audit.md`), this preparation plan organizes the exact candidate image collection, establishes tool recommendations, preserves our group-based stratification, and establishes quality-control checks prior to manual annotation.

### Table 1: Whole-Insect Candidate Dataset vs. Excluded Images

| Category | Count | Status for YOLO Object Detection | Reason / Rationale |
| :--- | :---: | :---: | :--- |
| **Candidate Whole-Insect Images** | **165** | **Included** | High-resolution images containing complete whole-body insect specimens suitable for bounding-box detection |
| &mdash; *Training Split (`train`)* | *110* | *Included* | Group-based training images preserving specimen IDs |
| &mdash; *Validation Split (`val`)* | *28* | *Included* | Group-based validation images for model evaluation |
| &mdash; *Test Split (`test`)* | *27* | *Strictly Held Out* | Group-based test images for final benchmark only |
| **Excluded Anatomical Subparts** | **10** | **Excluded** | Microscopic slide images depicting detached insect heads, abdomens, or antennae (9 in train, 1 in val) |
| **Excluded Byte Duplicates** | **5** | **Excluded** | Identical SHA-256 intra-folder duplicate copies (`- Copy.jpg`, `(1).jpg`) |
| **Excluded Camera RAW File** | **1** | **Excluded** | Proprietary Canon raw format (`IMG_7023.CR3`) |
| **Total Images on Disk** | **181** | — | Starting raw collection in `Original Images/Health card/` |

---

## 2. Species & Split Breakdown of the 165 Candidate Images

The candidate manifest [annotations/yolo_candidate_manifest.csv](file:///c:/Users/Renuka/Desktop/agri/annotations/yolo_candidate_manifest.csv) preserves the exact 8-class taxonomy and specimen-group stratification:

| Class ID | Species Name & Common Label | Train ($n$) | Val ($n$) | Test ($n$ - Held Out) | Total Candidates |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **0** | `Callosobruchus sp (pulse beetle_PB)` | 44 | 9 | 13 | **66** |
| **1** | `carpophilius dimidiatus (sap beetle_SAPB)` | 11 | 2 | 2 | **15** |
| **2** | `carpophilius dimidiatus (sap beetle_SB)` | 11 | 5 | 3 | **19** |
| **3** | `Lasioderma serricorne (cigarette beetle_CB)` | 8 | 1 | 1 | **10** |
| **4** | `Oryzaephilus surinamensis (saw tooth beetle_STB)` | 10 | 2 | 2 | **14** |
| **5** | `Rhyzopertha dominica (lesser grain borer_LGB)` | 9 | 1 | 1 | **11** |
| **6** | `Sitophilus sp (maize weevil_SZ)` | 11 | 3 | 3 | **17** |
| **7** | `Tribolium sp (rust red flour beetle_RFB)` | 6 | 5 | 2 | **13** |
| **Total** | **All 8 Biological Classes** | **110** | **28** | **27** | **165** |

*Note: The 10 detached microscopic subpart images (4 in Class 0, 1 in Class 2, 2 in Class 3, 2 in Class 4, 1 in Class 5) have been systematically excluded to prevent false-positive detector learning.*

---

## 3. Evaluation & Recommendation of Annotation Tools

We evaluated the two leading bounding-box labeling platforms:

### 3.1 CVAT (Computer Vision Annotation Tool) vs. LabelImg

| Evaluation Criteria | CVAT (Computer Vision Annotation Tool) | LabelImg (Standalone Desktop GUI) |
| :--- | :--- | :--- |
| **Architecture** | Web/Docker-based client-server platform | Lightweight, local Python desktop application |
| **Setup Complexity on Windows** | **High**: Requires Docker Desktop, WSL2 Linux backend, local database containers, or uploading private 1.9 GB image files to a cloud server | **Very Low**: Installed via simple `pip install labelImg` and runs instantly in a local window |
| **Network & Privacy** | Requires internet/cloud account or container ports | **100% Offline & Local**: All data remains strictly on your PC |
| **Export Formats** | Multi-format (COCO, VOC, YOLO, TFRecord) | Direct native YOLO format toggle (`YOLO` text format) |
| **Learning Curve** | Moderate to Steep (user permissions, task setups) | **Minimal (Ideal for Beginners)**: Intuitive point-and-click GUI |
| **Recommendation** | Recommended for large multi-annotator teams | **STRONGLY RECOMMENDED for this research project** |

### 3.2 LabelImg Recommendation
**LabelImg** is the recommended tool for our stored grain insect dataset. It allows the researcher to directly open images, draw rectangles, and instantly save corresponding `.txt` companion files formatted specifically for YOLO without format conversions.

---

## 4. Standardized YOLO Annotation Protocol

### 4.1 Bounding-Box Drawing Rules
1. **Tight Boundary Box**: Draw the bounding box closely enclosing the beetle's chitinous exoskeleton, including visible antennae and legs if extended. Avoid generous blank borders.
2. **Multiple Insect Handling**: In phone images containing multiple insects (e.g., 5 to 15 specimens on a health card), draw a separate, distinct box around **each individual insect**. Do not group multiple insects into one large box.
3. **Occlusions & Touching Insects**: If two beetles are touching or partially overlapping, draw two separate bounding boxes representing each insect's visible body.
4. **No Debris or Grain Annotations**: Only annotate insects. Do not annotate grain kernels, cracked seeds, dust, or ruler markings.
5. **Species Consistency**: Assign the exact integer class ID ($0$ to $7$) matching the ground-truth specimen taxonomy.

### 4.2 YOLO Annotation Coordinate Syntax
Every annotated image `image_name.jpg` produces a companion `image_name.txt` file containing one row per insect:
```text
<class_id> <x_center> <y_center> <width> <height>
```
* **`<class_id>`**: Integer from `0` to `7`.
* **`<x_center>`**: Horizontal center of the box divided by image width ($0.0 \le x \le 1.0$).
* **`<y_center>`**: Vertical center of the box divided by image height ($0.0 \le y \le 1.0$).
* **`<width>`**: Box width divided by image width ($0.0 < w \le 1.0$).
* **`<height>`**: Box height divided by image height ($0.0 < h \le 1.0$).

---

## 5. Dataset Directory Structure for YOLO

To maintain group-based stratification and complete isolation of the test cohort, the planned YOLO directory structure is organized as follows:

```text
C:\Users\Renuka\Desktop\agri\
├── dataset_yolo/
│   ├── data.yaml                       # YOLO dataset configuration file
│   ├── classes.txt                     # Ordered list of 8 class names (IDs 0-7)
│   ├── images/
│   │   ├── train/                      # 110 candidate whole-insect images
│   │   ├── val/                        # 28 candidate whole-insect images
│   │   └── test/                       # 27 candidate whole-insect images (HELD OUT)
│   └── labels/
│       ├── train/                      # Matching .txt annotation files
│       ├── val/                        # Matching .txt annotation files
│       └── test/                       # Matching .txt annotation files (for final eval only)
```

### Planned `data.yaml` Specification:
```yaml
path: C:/Users/Renuka/Desktop/agri/dataset_yolo
train: images/train
val: images/val
test: images/test

nc: 8
names:
  0: Callosobruchus sp (pulse beetle_PB)
  1: carpophilius dimidiatus (sap beetle_SAPB)
  2: carpophilius dimidiatus (sap beetle_SB)
  3: Lasioderma serricorne (cigarette beetle_CB)
  4: Oryzaephilus surinamensis  (saw tooth beetle_STB)
  5: Rhyzopertha dominica (lesser grain borer_LGB)
  6: Sitophilus sp (maize weevil_SZ)
  7: Tribolium sp (rust red flour beetle_RFB
```

---

## 6. Pre-Training Quality Control (QC) Checklist

Before training any YOLO model, an automated validation script will verify all generated annotations against this 8-point checklist:

1. **File Pair Completeness**: Every image in `images/` has a matching `.txt` file in `labels/` (and images with zero insects have an empty `.txt` file).
2. **Valid Class IDs**: All class IDs are integers in the closed range $[0, 7]$.
3. **Coordinate Normalization**: All coordinate values ($x, y, w, h$) are valid floats strictly between $0.0$ and $1.0$.
4. **Boundary Compliance**: Calculated box corners satisfy $0.0 \le x_{\text{min}} < x_{\text{max}} \le 1.0$ and $0.0 \le y_{\text{min}} < y_{\text{max}} \le 1.0$.
5. **No Duplicate Overlapping Boxes**: No two bounding boxes in the same file have an Intersection over Union (IoU) $> 0.95$ with the identical class label.
6. **No Missed Whole Insects**: Visual sample audit ensuring all clearly distinguishable insects on the health card received a box.
7. **Taxonomy & Subtype Verification**: Verified separation between Class 1 (`SAPB`) and Class 2 (`SB`).
8. **Specimen-Group Stratification**: Verified that no `specimen_group_id` crosses between `train/` and `val/`.

---

## 7. How to Annotate Your First Image (Step-by-Step)

Follow these exact steps to test annotating your first insect image:

### Step 1: Install and Launch LabelImg
In your PowerShell terminal, run:
```powershell
pip install labelImg
labelImg
```

### Step 2: Configure LabelImg for YOLO
1. On the left toolbar, click the format button (which may initially say **"PascalVOC"**) until it switches to **"YOLO"**.
2. Go to **View** menu &rarr; enable **"Auto Save Mode"**.

### Step 3: Open an Image Directory
1. Click **"Open Dir"** on the left toolbar.
2. Select your training image folder (or select `Original Images/Health card/Sitophilus sp _SZ`).
3. Click **"Change Save Dir"** &rarr; select your intended labels folder.

### Step 4: Draw Your First Bounding Box
1. Press the shortcut key **`w`** (or click **"Create RectBox"**).
2. Click and drag a tight box around the first beetle.
3. In the popup dialogue, select or type the exact class name (e.g. `Sitophilus sp (maize weevil_SZ)` &rarr; Class ID 6).
4. If there are other insects in the same image, press **`w`** again and draw a box around each one.
5. Click **"Next Image"** (or press key **`d`**). LabelImg will automatically save the companion `.txt` file.

---

## 8. Status & Next Step

* **Candidate Manifest Generated**: `annotations/yolo_candidate_manifest.csv` (175 rows: 165 candidates, 10 excluded subparts).
* **Dataset & Files Protected**: No original images, Excel files, classification manifests, checkpoints, or Streamlit files were modified.
* **No Guessed Bounding Boxes Generated**: Zero synthetic or guessed bounding boxes were created.
* **Ready for User Confirmation**: Please confirm when you are ready to set up the `dataset_yolo/` folders and begin annotating your first batch of images.
