# AgriVision-AI: Identification of Stored-Grain Insect Species

An end-to-end deep learning research platform for automated **classification** and **object detection** of stored-grain insect pests across smartphone health-card photographs and microscopic specimen scans, featuring an interactive Streamlit web interface.

---

## Key Features

- **Multi-Architecture 8-Class Insect Classification**:
  - **Custom CNN** (4-block convolutional baseline trained from scratch)
  - **MobileNetV2** (ImageNet transfer learning, lightweight deployment)
  - **ResNet50** (ImageNet-V2 transfer learning with locked BatchNorm statistics)
  - Side-by-side **Three-Model Comparison Benchmark** with consensus/divergence analysis and full 8-class probability distributions.
- **YOLOv8n 7-Class Object Detection**:
  - Multi-insect bounding-box localization and species counting on health-card and microscopic images using `Runs/detect/yolo_7class_pilot/weights/best.pt`.
  - Configurable confidence threshold and class-agnostic NMS (`agnostic_nms=True`) to prevent duplicate multi-class boxes on the same insect.
- **Data Integrity & Leakage Prevention**:
  - SHA-256 deduplication and group-stratified splits (`specimen_group_id`) ensuring zero specimen leakage across `train`, `val`, and `test`.
  - Comprehensive audit and evaluation reports in `Output/reports/`.

---

## Technologies Used

- **Deep Learning & Computer Vision**: PyTorch, Torchvision, Ultralytics YOLOv8, OpenCV, Pillow
- **Web Interface**: Streamlit
- **Data & Evaluation**: Pandas, NumPy, SciPy, Scikit-learn, Matplotlib, PyYAML

---

## Model Details

### 1. Image Classification Models (8 Classes)
Trained on $224 \times 224$ RGB images covering 8 stored-grain pest categories:
`Callosobruchus sp. (PB)`, `Carpophilus dimidiatus (SAPB)`, `Carpophilus dimidiatus (SB)`, `Lasioderma serricorne (CB)`, `Oryzaephilus surinamensis (STB)`, `Rhyzopertha dominica (LGB)`, `Sitophilus sp. (SZ)`, and `Tribolium sp. (RFB)`.

| Model | Checkpoint Path | Size | Role |
| :--- | :--- | :---: | :--- |
| **Custom CNN** | `Models/classification/best_cnn_model.pt` | `16.51 MB` | Scratch baseline |
| **MobileNetV2** | `Models/classification/best_mobilenetv2_model.pt` | `8.84 MB` | Lightweight transfer learning |
| **ResNet50** | `Models/classification/best_resnet50_model.pt` | `90.17 MB` | Deep residual transfer learning |

### 2. Object Detection Model (YOLOv8n, 7 Classes)
- **Selected Checkpoint**: `Runs/detect/yolo_7class_pilot/weights/best.pt` (`6.19 MB`, Epoch `28`)
- **Included Classes (`0–6`)**: `PB`, `SB`, `CB`, `STB`, `LGB`, `SZ`, `RFB` (`SAPB` excluded due to insufficient annotated examples: `4` train boxes, `0` val boxes).
- **Validation Performance (`23` clean val images, `70` boxes)**: `Precision = 0.7879`, `Recall = 0.8195`, `mAP@0.50 = 0.7991`, `mAP@0.50:0.95 = 0.6259`.
- **Apples-to-Apples Clean Validation (`19` clean val images, `47` boxes)**: `Precision = 0.9163`, `Recall = 0.7314`, `mAP@0.50 = 0.7536`, `mAP@0.50:0.95 = 0.6144` (outperformed Experiment 2's `mAP@0.50 = 0.7163`).
- **Held-Out Test Complete Subset (`12` completely annotated test images, `27` boxes across `4` classes: `PB`, `SB`, `STB`, `RFB`)**: `Precision = 0.9759`, `Recall = 0.9931`, `mAP@0.50 = 0.9950`, `mAP@0.50:0.95 = 0.7966`.

---

## Project Structure

```text
agri/
├── app/
│   ├── main.py                  # Streamlit web application (classification + YOLOv8n detection)
│   └── model_loader.py          # Checkpoint loading & inference utilities
├── Code/
│   ├── classification/          # Custom CNN, MobileNetV2, and ResNet50 training scripts
│   ├── data/                    # Preprocessing & group-stratified splitting scripts
│   ├── utils/                   # Path & label helpers
│   ├── check_duplicates.py      # SHA-256 duplicate audit
│   ├── create_label_manifest.py # Manifest builder
│   ├── inspect_dataset.py       # Dataset inspection utilities
│   └── verify_labels.py         # Label verification
├── annotations/                 # Dataset & split manifests (CSV)
├── Models/classification/       # Trained classification checkpoints (.pt)
├── Runs/detect/yolo_7class_pilot/
│   ├── weights/best.pt          # Selected YOLOv8n 7-class checkpoint
│   └── ...                      # Training curves, confusion matrix, metrics JSON
├── Output/
│   ├── figures/                 # Classification training curves & confusion matrices
│   └── reports/                 # Audit, comparison, test evaluation, and completion reports
├── tests/                       # Manifest verification tests
├── project_config.yaml          # Workspace configuration
├── requirements.txt             # Core Python dependencies
└── .gitignore                   # Excludes raw images, datasets, caches, secrets
```

---

## Installation Instructions

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Renu-111/AgriVision-AI.git
   cd AgriVision-AI
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # Linux/macOS:
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   pip install torch torchvision ultralytics streamlit opencv-python
   ```

4. **Model Weights**:
   - Ensure the 4 model checkpoints (`best_cnn_model.pt`, `best_mobilenetv2_model.pt`, `best_resnet50_model.pt`, and `Runs/detect/yolo_7class_pilot/weights/best.pt`) are present in their expected paths (via Git LFS pull `git lfs pull` if tracked with LFS, or downloaded from GitHub Releases).

---

## Running the Streamlit Application

From the project root:

```bash
streamlit run app/main.py
```

### Usage Instructions
1. Open the local URL shown in the terminal (default `http://localhost:8501`).
2. Choose an **Analysis Mode** in the sidebar:
   - **Single Model Inference**: Run `ResNet50`, `MobileNetV2`, or `Custom CNN` to view top-3 predictions, confidence scores, entomological profile, and 8-class probabilities.
   - **Three-Model Comparison Benchmark**: Compare all three classification models side-by-side on the same image.
   - **YOLOv8n Insect Detection (7-Class)**: Detect and count multiple insects with bounding boxes, species labels, and confidence scores (adjust the confidence threshold and `agnostic_nms` toggle in the sidebar).
3. Upload a `.jpg`, `.jpeg`, or `.png` insect image via **Upload Image File**. *(Note: "Select Sample Validation Image" requires the local `Original Images/` dataset folder, which is excluded from Git.)*

---

## Model Evaluation Limitations & Disclaimer

- **4-Class Complete-Subset Test Scope**: Only `12` completely annotated test images (`PB`, `SB`, `STB`, `RFB`) were evaluated quantitatively on `test`; `CB`, `LGB`, and `SZ` had only partially annotated dense-cluster test images and were excluded from the clean test subset.
- **`SAPB` Excluded from YOLOv8n**: *Carpophilus dimidiatus* (`SAPB`) had only `4` training boxes and `0` validation boxes and is **not** detected by the 7-class YOLO model.
- **Microscopic Domain Gap (`SB` & `RFB`)**: `SB` and `RFB` had `0` microscopic `.tif` slides in training while validation contained microscopic plates, reducing microscopic generalization for those two classes.
- **Research Prototype**: This software is an academic research prototype for experimental screening only and is not certified for regulatory quarantine or commercial grain grading without verification by a qualified entomologist.
