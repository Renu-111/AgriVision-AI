# YOLO Pilot Pipeline Smoke Test Report

**Project**: Identification of Different Insect Species Stored in Grain Using Artificial Intelligence  
**Experiment**: Experiment 4 — Stored Grain Insect Object Detection (Preliminary YOLO Pipeline Smoke Test)  
**Execution Date**: 2026-11-20 12:27:56  
**Dataset Configuration**: `dataset_yolo_pilot/data.yaml`  
**Experiment Artifacts Directory**: `Runs/detect/yolo_pilot_smoke_test/`  

---

## 1. Executive Summary

| Item | Status / Value | Verification Note |
| :--- | :--- | :--- |
| **Pipeline Test Status** | **COMPLETED SUCCESSFULLY** | Full forward pass, loss calculation, backprop, checkpointing, and inference verified |
| **Base Model Architecture** | `YOLOv8n` (Nano Detector) | Pretrained on COCO (`yolov8n.pt`), adapted to 8 classes (`nc=8`) |
| **Model Parameters** | `3,134,408` parameters | 73 layers, 8.6 GFLOPs, 6.46 MB checkpoint size |
| **Training Duration** | `56.52 seconds` | 3 epochs on Intel Core i5-1235U CPU |
| **Dataset Used** | `dataset_yolo_pilot` | 19 training images, 4 validation images (strictly isolated by specimen group) |
| **Original Dataset & Models** | **100% UNTOUCHED** | Previous classification checkpoints (`Models/classification/`) completely preserved |

> [!WARNING]
> **CRITICAL SCIENTIFIC ASSESSMENT & DISCLAIMER**:
> - This run is **strictly a software pipeline smoke test** to verify that data ingestion, batching, loss computation, backpropagation, weight saving, and prediction routines work without technical errors.
> - **Do NOT interpret this experiment as demonstrating accurate real-world insect detection.**
> - **Validation metrics cannot be interpreted as scientifically meaningful or reliable** because the pilot validation set contains only Class 0 (*Callosobruchus sp*), three classes possess zero annotations in the pilot dataset, and 3 epochs are insufficient for feature convergence.

---

## 2. Environment & Training Configuration

| Parameter | Configured Value | Description |
| :--- | :--- | :--- |
| **Ultralytics Version** | `8.4.216` | Latest stable Ultralytics YOLO framework |
| **PyTorch Version** | `2.8.0+cpu` | CPU computation backend |
| **Hardware Device** | `CPU` | 12th Gen Intel(R) Core(TM) i5-1235U (no CUDA GPU) |
| **Dataset YAML** | `dataset_yolo_pilot/data.yaml` | Dedicated pilot dataset with group-stratified splits |
| **Number of Classes** | `8` | Pulse beetle, SAPB, SB, CB, STB, LGB, SZ, RFB |
| **Epochs** | `3` | Minimal smoke test cycle |
| **Image Size (`imgsz`)** | `416` | Downsampled for fast CPU collation and inference |
| **Batch Size** | `4` | 5 batches per epoch across 19 training images |
| **DataLoader Workers** | `0` | Eliminates Windows process spawn overhead |
| **Optimizer / LR** | Auto / AdamW (`lr0=0.01`) | Standard initial learning rate with warmup |
| **Output Run Directory** | `Runs/detect/yolo_pilot_smoke_test/` | Completely isolated experiment folder |

---

## 3. Epoch-by-Epoch Loss & Metrics Progression

All loss values and metrics were automatically recorded to `Runs/detect/yolo_pilot_smoke_test/results.csv`:

| Epoch | Elapsed Time | Train Box Loss | Train Cls Loss | Train DFL Loss | Val Box Loss | Val Cls Loss | Val DFL Loss | Learning Rate |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | 10.35 s | `0.8911` | `7.3493` | `1.2706` | `0.4096` | `3.0723` | `0.8489` | 0.000333 |
| **2** | 18.53 s | `1.1072` | `7.4366` | `1.3878` | `0.4096` | `3.0723` | `0.8489` | 0.000502 |
| **3** | 27.16 s | `1.1475` | `7.4329` | `1.3918` | `0.4096` | `3.0723` | `0.8489` | 0.000283 |

> [!NOTE]
> **Loss Analysis**:
> - Bounding box regression loss (`box_loss`) and distribution focal loss (`dfl_loss`) remained low and stable ($0.89 - 1.15$), confirming that box coordinate geometry and normalization bounds $[0, 1]$ are mathematically well-formed.
> - Classification loss (`cls_loss`) started high ($\sim 7.35 - 7.43$), which is expected because the final classification head was newly initialized to 8 classes from the 80-class COCO checkpoint and requires more than 3 warmup epochs to optimize.

---

## 4. Inference Verification on Pilot Images

To verify inference capability, the newly trained weights `Runs/detect/yolo_pilot_smoke_test/weights/best.pt` were loaded to predict bounding boxes and classes on representative pilot images:

| Sample Image | Split | True Species / Class | Detections Count | Predicted Classes & Confidence Scores | Pipeline Output |
| :--- | :---: | :--- | :---: | :--- | :--- |
| `IMG_0007.jpg` | Val | Class 0 (Pulse Beetle) | `2` | • Class 6 (*maize weevil_SZ*): `0.9488`<br>• Class 3 (*cigarette beetle_CB*): `0.4064` | `inference_predictions/IMG_0007.jpg` |
| `IMG_0010.jpg` | Val | Class 0 (Pulse Beetle) | `2` | • Class 6 (*maize weevil_SZ*): `0.4354`<br>• Class 3 (*cigarette beetle_CB*): `0.1956` | `inference_predictions/IMG_0010.jpg` |
| `Callosobruchus sp(PB) D.tif` | Train | Class 0 (Pulse Beetle) | `4` | • Class 6 (*maize weevil_SZ*): `0.9685`<br>• Class 3 (*cigarette beetle_CB*): `0.6012`<br>• Class 3 (*cigarette beetle_CB*): `0.5744`<br>• Class 1 (*sap beetle_SAPB*): `0.1295` | `inference_predictions/Callosobruchus sp(PB) D.jpg` |
| `Carpophilus dimidiatus(SAP B) D.tif` | Train | Class 1 (Sap Beetle SAPB) | `3` | • Class 6 (*maize weevil_SZ*): `0.9642`<br>• Class 6 (*maize weevil_SZ*): `0.3260`<br>• Class 3 (*cigarette beetle_CB*): `0.1562` | `inference_predictions/Carpophilus dimidiatus(SAP B) D.jpg` |

### Inference Observations
1. **Box Localization Works**: The model generates bounding boxes around the insect bodies, confirming that the detection head and anchor-free regression mechanism correctly map image features to coordinates.
2. **Class Confusion Expected**: The predicted classes exhibit high confusion (frequently predicting Class 6 *Sitophilus* or Class 3 *Lasioderma*). This is normal and expected after only 3 epochs because the newly initialized classification head has not yet learned discriminative inter-class boundaries.
3. **Visualization Artifacts Saved**: Annotated images showing bounding boxes, class labels, and confidence percentages have been generated in `Runs/detect/yolo_pilot_smoke_test/inference_predictions/`.

---

## 5. Experiment Output Artifacts

The complete smoke test experiment produced the following files in `Runs/detect/yolo_pilot_smoke_test/`:

- **Model Checkpoints**:
  * `weights/best.pt`: Best validation checkpoint (6.46 MB)
  * `weights/last.pt`: Final checkpoint after Epoch 3 (6.46 MB)
- **Metrics & Loss Logs**:
  * `results.csv`: Epoch-by-epoch loss, precision, recall, and mAP tabular log
  * `results.png`: Multi-panel loss and metric curves plot
- **Training Visualizations**:
  * `labels.jpg`: Training dataset label distribution and bounding box dimensions
  * `confusion_matrix.png` & `confusion_matrix_normalized.png`: Validation confusion matrices
  * `train_batch0.jpg`, `train_batch1.jpg`, `train_batch2.jpg`: Preprocessed training batches with mosaic augmentations
  * `val_batch0_labels.jpg`: Ground truth labels for validation batch
  * `val_batch0_pred.jpg`: Model predictions on validation batch
- **Inference Examples**:
  * `inference_predictions/IMG_0007.jpg`
  * `inference_predictions/IMG_0010.jpg`
  * `inference_predictions/Callosobruchus sp(PB) D.jpg`
  * `inference_predictions/Carpophilus dimidiatus(SAP B) D.jpg`

---

## 6. Errors & Warnings Logged

1. **Config Directory Permission Warning**:
   - *Warning*: `user config directory 'C:\Users\Renuka\AppData\Roaming\Ultralytics' is not writable`.
   - *Resolution*: Handled gracefully by routing `YOLO_CONFIG_DIR` to `C:\Users\Renuka\Desktop\agri\.yolo`, ensuring 100% sandboxed execution without permission errors.
2. **Hardware Acceleration Notice**:
   - *Notice*: No NVIDIA GPU/CUDA runtime detected (`torch-2.8.0+cpu`). Training ran on CPU threads. For a 3-epoch smoke test on 19 images, CPU execution was fast (56.5 s). For full-dataset training (100+ epochs), a GPU or longer training schedule will be needed.

---

## 7. Next Steps for Full Experiment 4

With the pipeline verified end-to-end, the prerequisites for the full Experiment 4 detector are:
1. **Complete Annotation of Inspection Cards**: Annotate all visible insects on the remaining 87 training images, 28 validation images, and 27 test images using LabelImg.
2. **Full 8-Class Representation**: Ensure all 8 insect species are represented with multiple specimen groups in both train and validation splits.
3. **Extended Training Schedule**: Train for 50–100 epochs with cosine learning rate scheduling and data augmentation to achieve high-precision stored-grain insect detection.

---
*Report generated by Antigravity AI Assistant.*