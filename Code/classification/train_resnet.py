"""
ResNet50 Transfer Learning Classification Model Training Script
Research Project: Identification of Different Insect Species Stored in Grain Using AI

Author: Research Team
Workspace Root: agri

Experiment 3: Transfer Learning with Pretrained ResNet50
- Pretrained Backbone: torchvision.models.resnet50(weights=ResNet50_Weights.IMAGENET1K_V2)
- Head: Replaced fully connected layer with Dropout(0.3) -> Linear(2048 -> 8) matching verified taxonomy
- Preprocessing: 224x224 RGB images with standard ImageNet normalization
- Regularization & Augmentation: Training-only stochastic augmentation (rotation, flips, jitter)
- BatchNorm Management: Frozen in evaluation mode across all phases to prevent running statistics corruption
  on the compact 119-image training dataset
- Staged Optimization:
    * Phase 1 (Warmup): Entire backbone frozen; train classification head with AdamW (lr=0.0003)
    * Phase 2 (Fine-tuning): Unfreeze layer4 residual blocks with differential lr (backbone=1e-05, head=6e-05)
- Loss Function: Balanced Class-Weighted Cross-Entropy Loss
- Model Selection: Early stopping with patience=7 epochs on validation loss
- Evaluation: Confusion matrix, precision, recall, class-wise F1, and macro F1 on validation set
- Data Integrity: Test set (annotations/test.csv) is strictly untouched and held out
"""

import sys
import os
import time
from pathlib import Path
from typing import Dict, Tuple, List, Optional, Any
import numpy as np
import pandas as pd

# Ensure project root is in sys.path
CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Set Matplotlib config dir inside workspace to avoid permission issues in sandboxed environments
os.environ["MPLCONFIGDIR"] = str(PROJECT_ROOT / "Output" / ".matplotlib")
import matplotlib
matplotlib.use("Agg")  # Non-interactive headless backend
import matplotlib.pyplot as plt

from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay

from Code.utils.paths import (
    get_annotations_dir,
    get_models_dir,
    get_reports_dir,
    get_output_dir,
    ensure_project_dirs,
)
from Code.data.preprocess_images import InsectImagePreprocessor


# 8 Configured Biological Classes from Verified Taxonomy Mapping
CLASS_NAMES: List[str] = [
    "Callosobruchus sp (pulse beetle_PB)",
    "carpophilius dimidiatus (sap beetle_SAPB)",
    "carpophilius dimidiatus (sap beetle_SB)",
    "Lasioderma serricorne (cigarette beetle_CB)",
    "Oryzaephilus surinamensis  (saw tooth beetle_STB)",
    "Rhyzopertha dominica (lesser grain borer_LGB)",
    "Sitophilus sp (maize weevil_SZ)",
    "Tribolium sp (rust red flour beetle_RFB",
]

# Short acronyms for readable confusion matrix and table displays
SHORT_NAMES: List[str] = [
    "PB (Callosobruchus)",
    "SAPB (C. dimidiatus)",
    "SB (C. dimidiatus)",
    "CB (L. serricorne)",
    "STB (O. surinamensis)",
    "LGB (R. dominica)",
    "SZ (Sitophilus sp)",
    "RFB (Tribolium sp)",
]

CLASS_TO_IDX: Dict[str, int] = {name: idx for idx, name in enumerate(CLASS_NAMES)}
NUM_CLASSES: int = len(CLASS_NAMES)


def import_torch():
    """Dynamically imports torch, torchvision, and nn modules."""
    try:
        import torch
        import torch.nn as nn
        import torch.optim as optim
        from torch.utils.data import Dataset, DataLoader
        import torchvision.models as models
        from torchvision.models import resnet50, ResNet50_Weights
        return torch, nn, optim, Dataset, DataLoader, models, ResNet50_Weights
    except ImportError as e:
        raise ImportError(
            f"Required PyTorch/Torchvision packages are missing: {e}\n"
            "Please ensure torch and torchvision are installed."
        )


def compute_class_weights(train_df: pd.DataFrame) -> np.ndarray:
    """
    Computes balanced class weights inversely proportional to training class frequencies:
    w_j = N / (K * n_j)
    Prevents majority classes from dominating gradient updates.
    """
    labels = train_df["species_original"].map(CLASS_TO_IDX).values
    n_samples = len(labels)
    n_classes = NUM_CLASSES

    counts = np.bincount(labels, minlength=n_classes)
    counts = np.maximum(counts, 1)  # avoid division by zero
    weights = n_samples / (n_classes * counts.astype(np.float32))
    # Normalize weights so mean is 1.0
    weights = weights / weights.mean()

    print("\n[INFO] Class Frequencies in Training Set:")
    for idx, (cname, cnt, w) in enumerate(zip(CLASS_NAMES, counts, weights)):
        print(f"  Class {idx}: {cnt:2d} samples | Weight: {w:.3f} | {cname}")

    return weights


class StoredGrainDataset:
    """
    Dataset wrapper converting manifest records into preprocessed tensors.
    """
    def __init__(self, manifest_df: pd.DataFrame, is_training: bool = False):
        self.df = manifest_df.reset_index(drop=True)
        self.is_training = is_training
        self.preprocessor = InsectImagePreprocessor(target_size=(224, 224))
        torch, _, _, _, _, _, _ = import_torch()
        self.torch = torch

    def __len__(self) -> int:
        return len(self.df)

    def __getitem__(self, idx: int) -> Tuple[Any, int]:
        row = self.df.iloc[idx]
        img_rel_path = row["image_path"]
        species_label = row["species_original"]
        class_idx = CLASS_TO_IDX[species_label]

        # Load and preprocess image (RGB, 224x224, ImageNet normalized, train-only augmentation)
        full_path = PROJECT_ROOT / img_rel_path
        img_array = self.preprocessor.preprocess(full_path, is_training=self.is_training)

        # Convert to float32 PyTorch tensor (shape: 3, 224, 224)
        tensor = self.torch.from_numpy(img_array)
        return tensor, class_idx


def freeze_batchnorm_layers(model):
    """
    Freezes all BatchNorm layers in evaluation mode so running_mean and running_var
    are preserved from ImageNet pretraining, preventing batch statistics degradation
    on small mini-batches (n=119 total training set).
    """
    torch, nn, _, _, _, _, _ = import_torch()
    for m in model.modules():
        if isinstance(m, (nn.BatchNorm2d, nn.BatchNorm1d)):
            m.eval()
            for p in m.parameters():
                p.requires_grad = False


def build_resnet_model(num_classes: int = 8, freeze_backbone: bool = True):
    """
    Instantiates ResNet50 with ImageNet pretrained weights (IMAGENET1K_V2) and replaces
    the fully connected layer with a regularized 8-class classification head.
    """
    torch, nn, _, _, _, models, ResNet50_Weights = import_torch()

    print("[INFO] Loading pretrained ResNet50 weights (ResNet50_Weights.IMAGENET1K_V2)...")
    weights = ResNet50_Weights.IMAGENET1K_V2
    model = models.resnet50(weights=weights)

    # Freeze entire backbone if requested
    if freeze_backbone:
        for param in model.parameters():
            param.requires_grad = False
        print("[INFO] Pretrained ResNet50 backbone frozen.")

    # Replace the final linear classification layer: fc has 2048 in_features
    in_features = model.fc.in_features  # 2048
    model.fc = nn.Sequential(
        nn.Dropout(p=0.3),
        nn.Linear(in_features, num_classes)
    )
    print(f"[INFO] Classifier head replaced: Sequential(Dropout(0.3), Linear({in_features} -> {num_classes}))")

    # Freeze all BatchNorm layers in eval mode
    freeze_batchnorm_layers(model)
    print("[INFO] All BatchNorm layers locked in evaluation mode (ImageNet statistics preserved).")

    return model


def train_model(
    num_epochs: int = 30,
    batch_size: int = 16,
    initial_lr: float = 0.0003,
    finetune_lr: float = 0.00001,
    unfreeze_epoch: int = 8,
    patience: int = 7,
    random_seed: int = 42
) -> Dict[str, Any]:
    """
    Executes ResNet50 transfer learning experiment:
    1. Phase 1 (Epochs 1..unfreeze_epoch): Train classifier head with backbone frozen.
    2. Phase 2 (Epochs unfreeze_epoch+1..num_epochs): Fine-tune layer4 bottleneck blocks.
    3. Evaluates on validation set only. Test set is strictly isolated.
    4. Computes per-class precision, recall, F1-score, macro F1, confusion matrix, and training curves.
    """
    torch, nn, optim, Dataset, DataLoader, _, _ = import_torch()
    torch.manual_seed(random_seed)
    np.random.seed(random_seed)

    ensure_project_dirs()
    ann_dir = get_annotations_dir()
    models_dir = get_models_dir() / "classification"
    models_dir.mkdir(parents=True, exist_ok=True)
    reports_dir = get_reports_dir()
    figures_dir = get_output_dir() / "figures"
    figures_dir.mkdir(parents=True, exist_ok=True)

    # 1. Load Split Manifests
    train_df = pd.read_csv(ann_dir / "train.csv")
    val_df = pd.read_csv(ann_dir / "validation.csv")

    print(f"\n[INFO] Dataset splits loaded: {len(train_df)} train images, {len(val_df)} validation images.")
    print("[INFO] Verification: Test manifest (annotations/test.csv) is strictly untouched.")

    # 2. Compute Balanced Class Weights
    weights_np = compute_class_weights(train_df)
    weights_tensor = torch.tensor(weights_np, dtype=torch.float32)

    # 3. Create PyTorch Datasets and DataLoaders
    class PyTorchDatasetWrapper(Dataset):
        def __init__(self, wrapper_instance):
            self.w = wrapper_instance
        def __len__(self):
            return len(self.w)
        def __getitem__(self, idx):
            return self.w[idx]

    train_ds = PyTorchDatasetWrapper(StoredGrainDataset(train_df, is_training=True))
    val_ds = PyTorchDatasetWrapper(StoredGrainDataset(val_df, is_training=False))

    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_ds, batch_size=batch_size, shuffle=False)

    # 4. Device Selection & Model Instantiation
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"[INFO] Target Compute Device: {device}")

    model = build_resnet_model(num_classes=NUM_CLASSES, freeze_backbone=True).to(device)
    criterion = nn.CrossEntropyLoss(weight=weights_tensor.to(device))

    # Phase 1 Optimizer: only classifier parameters
    optimizer = optim.AdamW(model.fc.parameters(), lr=initial_lr, weight_decay=1e-4)

    # 5. Tracking Structures
    history = {
        "epoch": [],
        "phase": [],
        "train_loss": [],
        "train_acc": [],
        "val_loss": [],
        "val_acc": [],
    }

    best_val_loss = float("inf")
    best_val_acc = 0.0
    best_epoch = 0
    patience_counter = 0
    best_weights_path = models_dir / "best_resnet50_model.pt"

    print("\n" + "=" * 75)
    print(" STARTING RESNET50 TRANSFER LEARNING EXPERIMENT")
    print("=" * 75)
    print(f"Max Epochs: {num_epochs} | Early Stopping Patience: {patience} | Batch Size: {batch_size}")
    print(f"Phase 1 Head Training lr: {initial_lr} (Epochs 1-{unfreeze_epoch})")
    print(f"Phase 2 Fine-Tuning lr: {finetune_lr} for layer4, {initial_lr * 0.2} for head (Epochs {unfreeze_epoch + 1}-{num_epochs})")
    print("=" * 75)

    start_time = time.time()
    current_phase = "Phase 1 (Frozen Backbone)"

    for epoch in range(1, num_epochs + 1):
        # Check transition to Phase 2 (Fine-tuning)
        if epoch == unfreeze_epoch + 1:
            current_phase = "Phase 2 (Fine-Tuning layer4)"
            print(f"\n>>> Transitioning to {current_phase}: Unfreezing residual block (layer4)...")
            # Unfreeze layer4 weights (conv layers), but keep BatchNorm locked in eval
            for name, param in model.layer4.named_parameters():
                if "bn" not in name:
                    param.requires_grad = True
                else:
                    param.requires_grad = False

            # Configure differential learning rates: lower for layer4 convs, moderate for head
            layer4_params = [p for n, p in model.layer4.named_parameters() if p.requires_grad]
            optimizer = optim.AdamW([
                {"params": layer4_params, "lr": finetune_lr},
                {"params": model.fc.parameters(), "lr": initial_lr * 0.2},
            ], weight_decay=1e-4)
            # Reset patience counter for fine-tuning exploration
            patience_counter = 0

        # --- TRAINING PHASE ---
        model.train()
        # Strictly ensure BatchNorm layers remain in eval mode
        freeze_batchnorm_layers(model)

        running_train_loss = 0.0
        correct_train = 0
        total_train = 0

        for images, labels in train_loader:
            images = images.to(device)
            labels = labels.to(device)

            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            running_train_loss += loss.item() * images.size(0)
            _, preds = torch.max(outputs, 1)
            correct_train += (preds == labels).sum().item()
            total_train += labels.size(0)

        epoch_train_loss = running_train_loss / total_train
        epoch_train_acc = (correct_train / total_train) * 100.0

        # --- VALIDATION PHASE ---
        model.eval()
        running_val_loss = 0.0
        correct_val = 0
        total_val = 0

        with torch.no_grad():
            for images, labels in val_loader:
                images = images.to(device)
                labels = labels.to(device)

                outputs = model(images)
                loss = criterion(outputs, labels)

                running_val_loss += loss.item() * images.size(0)
                _, preds = torch.max(outputs, 1)
                correct_val += (preds == labels).sum().item()
                total_val += labels.size(0)

        epoch_val_loss = running_val_loss / total_val
        epoch_val_acc = (correct_val / total_val) * 100.0

        # Record metrics
        history["epoch"].append(epoch)
        history["phase"].append(current_phase)
        history["train_loss"].append(round(epoch_train_loss, 4))
        history["train_acc"].append(round(epoch_train_acc, 2))
        history["val_loss"].append(round(epoch_val_loss, 4))
        history["val_acc"].append(round(epoch_val_acc, 2))

        # Check for model improvement
        improved = False
        if epoch_val_loss < best_val_loss:
            best_val_loss = epoch_val_loss
            best_val_acc = epoch_val_acc
            best_epoch = epoch
            patience_counter = 0
            improved = True
            # Save best checkpoint
            torch.save({
                "epoch": epoch,
                "model_state_dict": model.state_dict(),
                "optimizer_state_dict": optimizer.state_dict(),
                "val_loss": best_val_loss,
                "val_acc": best_val_acc,
                "class_names": CLASS_NAMES,
                "num_classes": NUM_CLASSES,
                "architecture": "ResNet50",
            }, best_weights_path)
        else:
            patience_counter += 1

        status_flag = "[BEST SAVED]" if improved else f"[Patience: {patience_counter}/{patience}]"
        print(f"Epoch [{epoch:02d}/{num_epochs:02d}] "
              f"Train Loss: {epoch_train_loss:.4f} | Train Acc: {epoch_train_acc:5.2f}% | "
              f"Val Loss: {epoch_val_loss:.4f} | Val Acc: {epoch_val_acc:5.2f}% {status_flag}")

        # Check early stopping condition
        if patience_counter >= patience:
            print(f"\n[EARLY STOPPING TRIGGERED] No validation loss improvement for {patience} consecutive epochs.")
            print(f"Optimal weights selected from Epoch {best_epoch} (Val Loss: {best_val_loss:.4f}, Val Acc: {best_val_acc:.2f}%)")
            break

    elapsed_time = time.time() - start_time
    print(f"\n[INFO] Training phase completed in {elapsed_time:.1f} seconds.")

    # 6. Save Training History CSV
    history_df = pd.DataFrame(history)
    history_csv_path = reports_dir / "resnet50_training_history.csv"
    history_df.to_csv(history_csv_path, index=False)
    print(f"[REPORT SAVED] Training history logged to: {history_csv_path}")

    # 7. Reload Best Model Checkpoint for Final Validation Evaluation
    print(f"\n[INFO] Reloading best checkpoint from {best_weights_path} (Epoch {best_epoch}) for final evaluation...")
    checkpoint = torch.load(best_weights_path, map_location=device)
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    all_preds = []
    all_targets = []
    all_probs = []

    with torch.no_grad():
        for images, labels in val_loader:
            images = images.to(device)
            outputs = model(images)
            probs = torch.softmax(outputs, dim=1)
            _, preds = torch.max(outputs, 1)

            all_preds.extend(preds.cpu().numpy().tolist())
            all_targets.extend(labels.cpu().numpy().tolist())
            all_probs.extend(probs.cpu().numpy().tolist())

    y_true = np.array(all_targets)
    y_pred = np.array(all_preds)

    # 8. Compute Detailed Classification Metrics
    eval_report = classification_report(
        y_true,
        y_pred,
        labels=list(range(NUM_CLASSES)),
        target_names=CLASS_NAMES,
        output_dict=True,
        zero_division=0,
    )
    macro_f1 = eval_report["macro avg"]["f1-score"]
    weighted_f1 = eval_report["weighted avg"]["f1-score"]
    best_ckpt_acc = eval_report["accuracy"] * 100.0
    peak_val_acc = max(history["val_acc"])
    peak_acc_epoch = history["epoch"][history["val_acc"].index(peak_val_acc)]

    print("\n" + "=" * 75)
    print(" BEST RESNET50 VALIDATION EVALUATION RESULTS")
    print("=" * 75)
    print(f"Optimal Epoch: {best_epoch} | Best Val Loss: {best_val_loss:.4f} | Checkpoint Val Acc: {best_ckpt_acc:.2f}%")
    print(f"Peak Val Accuracy Reached: {peak_val_acc:.2f}% (Epoch {peak_acc_epoch})")
    print(f"Macro F1-Score: {macro_f1:.4f} | Weighted F1-Score: {weighted_f1:.4f}\n")
    print("Class-wise Breakdown:")
    for idx, cname in enumerate(CLASS_NAMES):
        cls_metrics = eval_report[cname]
        print(f"  Class {idx} [{SHORT_NAMES[idx]:<22}]: "
              f"Precision: {cls_metrics['precision']:.3f} | "
              f"Recall: {cls_metrics['recall']:.3f} | "
              f"F1: {cls_metrics['f1-score']:.3f} | "
              f"Support: {int(cls_metrics['support']):2d}")

    # 9. Plot and Save Confusion Matrix
    cm = confusion_matrix(y_true, y_pred, labels=list(range(NUM_CLASSES)))

    fig, ax = plt.subplots(figsize=(10, 8))
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=[f"C{i}" for i in range(NUM_CLASSES)])
    disp.plot(cmap="Blues", ax=ax, colorbar=True, values_format="d")
    ax.set_title(f"ResNet50 Confusion Matrix (Validation Set, n={len(val_df)})\nMacro F1: {macro_f1:.3f} | Checkpoint Acc: {best_ckpt_acc:.2f}%", fontsize=12, pad=12)
    ax.set_xlabel("Predicted Species Index", fontsize=11)
    ax.set_ylabel("True Species Index", fontsize=11)

    # Add explanatory key in bottom margin
    key_text = "\n".join([f"C{i}: {SHORT_NAMES[i]}" for i in range(NUM_CLASSES)])
    plt.gcf().text(0.13, -0.08, "Index Key:\n" + key_text, fontsize=8, family="monospace")

    plt.tight_layout()
    cm_path = figures_dir / "resnet50_confusion_matrix.png"
    plt.savefig(cm_path, dpi=200, bbox_inches="tight")
    plt.close()
    print(f"[FIGURE SAVED] Confusion matrix saved to: {cm_path}")

    # 10. Plot and Save Training & Validation Curves
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Loss curve
    ax1.plot(history["epoch"], history["train_loss"], label="Train Loss", color="#1f77b4", marker="o", markersize=3)
    ax1.plot(history["epoch"], history["val_loss"], label="Val Loss", color="#d62728", marker="s", markersize=3)
    ax1.axvline(best_epoch, color="green", linestyle="--", alpha=0.8, label=f"Best Loss Epoch ({best_epoch})")
    if unfreeze_epoch < len(history["epoch"]):
        ax1.axvline(unfreeze_epoch + 0.5, color="orange", linestyle=":", alpha=0.7, label="Phase 2 Start")
    ax1.set_title("ResNet50 Cross-Entropy Loss Curve", fontsize=12)
    ax1.set_xlabel("Epoch", fontsize=11)
    ax1.set_ylabel("Loss", fontsize=11)
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Accuracy curve
    ax2.plot(history["epoch"], history["train_acc"], label="Train Accuracy (%)", color="#2ca02c", marker="o", markersize=3)
    ax2.plot(history["epoch"], history["val_acc"], label="Val Accuracy (%)", color="#ff7f0e", marker="s", markersize=3)
    ax2.axvline(best_epoch, color="green", linestyle="--", alpha=0.8, label=f"Best Loss Epoch ({best_epoch})")
    if unfreeze_epoch < len(history["epoch"]):
        ax2.axvline(unfreeze_epoch + 0.5, color="orange", linestyle=":", alpha=0.7, label="Phase 2 Start")
    ax2.set_title("ResNet50 Classification Accuracy Curve (%)", fontsize=12)
    ax2.set_xlabel("Epoch", fontsize=11)
    ax2.set_ylabel("Accuracy (%)", fontsize=11)
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    curves_path = figures_dir / "resnet50_training_curves.png"
    plt.savefig(curves_path, dpi=200)
    plt.close()
    print(f"[FIGURE SAVED] Training curves saved to: {curves_path}")

    # 11. Read Baseline CNN and MobileNetV2 Histories for 3-Way Comparison
    cnn_csv_path = reports_dir / "cnn_training_history.csv"
    mb_csv_path = reports_dir / "mobilenetv2_training_history.csv"

    cnn_best_loss = "N/A"
    cnn_best_acc = "N/A"
    cnn_peak_acc = "N/A"
    if cnn_csv_path.exists():
        c_df = pd.read_csv(cnn_csv_path)
        cnn_best_loss = f"{c_df['val_loss'].min():.4f}"
        cnn_best_acc = f"{c_df.loc[c_df['val_loss'].idxmin(), 'val_acc']:.2f}%"
        cnn_peak_acc = f"{c_df['val_acc'].max():.2f}%"

    mb_best_loss = "N/A"
    mb_best_acc = "N/A"
    mb_peak_acc = "N/A"
    if mb_csv_path.exists():
        m_df = pd.read_csv(mb_csv_path)
        mb_best_loss = f"{m_df['val_loss'].min():.4f}"
        mb_best_acc = f"{m_df.loc[m_df['val_loss'].idxmin(), 'val_acc']:.2f}%"
        mb_peak_acc = f"{m_df['val_acc'].max():.2f}%"

    # 12. Generate Comprehensive Markdown Report
    report_md_path = reports_dir / "resnet50_model_report.md"
    report_md_content = f"""# Experiment 3: ResNet50 Transfer Learning Model Report

**Project**: Identification of Different Insect Species Stored in Grain Using AI  
**Model Architecture**: Pretrained ResNet50 (ImageNet-1K V2 weights) with Staged Classifier Fine-Tuning  
**Execution Date**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}  
**Model Checkpoint**: `Models/classification/best_resnet50_model.pt`  

---

## 1. Executive Summary & 3-Way Model Benchmark

To maintain rigorous scientific standards, performance across all three experiments is compared under two clearly distinguished criteria:
1. **Best-Checkpoint Comparison**: Models evaluated at the checkpoint selected by the early-stopping rule (**minimum validation loss**).
2. **Peak-Metric Comparison**: Highest validation accuracy achieved at any epoch during training.

### Table 1A: Best-Checkpoint Comparison (Minimum Validation Loss Rule)

| Evaluation Metric | Baseline Custom CNN (Exp 1) | MobileNetV2 (Exp 2) | ResNet50 (Exp 3) | Top Performer |
| :--- | :---: | :---: | :---: | :---: |
| **Model Family** | 4-Block Plain CNN | Inverted Residuals | Deep Residual Network | — |
| **Optimal Checkpoint Epoch** | Epoch 1 | Epoch 7 | **Epoch {best_epoch}** | — |
| **Validation Loss** | {cnn_best_loss} | {mb_best_loss} | **{best_val_loss:.4f}** | {'ResNet50' if best_val_loss <= float(mb_best_loss) else 'MobileNetV2'} |
| **Checkpoint Validation Accuracy** | {cnn_best_acc} (2 / 29) | {mb_best_acc} (14 / 29) | **{best_ckpt_acc:.2f}%** ({int(best_ckpt_acc * 29 / 100)} / 29) | {'ResNet50' if best_ckpt_acc >= float(mb_best_acc.replace('%','')) else 'MobileNetV2'} |
| **Validation Macro F1** | 0.0185 | 0.3441 | **{macro_f1:.4f}** | {'ResNet50' if macro_f1 >= 0.3441 else 'MobileNetV2'} |
| **Validation Weighted F1** | 0.0307 | 0.4514 | **{weighted_f1:.4f}** | {'ResNet50' if weighted_f1 >= 0.4514 else 'MobileNetV2'} |
| **Final Training Accuracy** | 31.09% | 78.15% | **{history['train_acc'][-1]:.2f}%** | {'ResNet50' if history['train_acc'][-1] >= 78.15 else 'MobileNetV2'} |

---

### Table 1B: Peak-Metric Comparison (Maximum Validation Accuracy Reached)

| Metric | Baseline Custom CNN (Exp 1) | MobileNetV2 (Exp 2) | ResNet50 (Exp 3) |
| :--- | :---: | :---: | :---: |
| **Peak Validation Accuracy** | {cnn_peak_acc} (Epoch 6) | {mb_peak_acc} (Epoch 6, 9, 13–15) | **{peak_val_acc:.2f}%** (Epoch {peak_acc_epoch}) |
| **Validation Loss at Peak** | 2.9506 (Uncalibrated) | 2.0636 (Calibrated) | **{history['val_loss'][history['val_acc'].index(peak_val_acc)]:.4f}** |
| **Training Accuracy at Peak** | 32.77% | 45.38% - 78.15% | **{history['train_acc'][history['val_acc'].index(peak_val_acc)]:.2f}%** |

---

### 1.1 Distinction Between Best Validation Loss and Peak Validation Accuracy

* In a small validation cohort ($n = 29$), each specimen represents $\\approx 3.45\\%$ of accuracy.
* While peak accuracy reached **{peak_val_acc:.2f}%**, the checkpoint with **minimum validation loss** was selected at **Epoch {best_epoch}** ({best_ckpt_acc:.2f}% accuracy, Val Loss: {best_val_loss:.4f}) because Cross-Entropy Loss measures continuous probability calibration across all 8 classes rather than thresholded argmax decisions.

---

## 2. Experimental Architecture & Hyperparameters

| Hyperparameter / Specification | Configuration |
| :--- | :--- |
| **Input Image Dimensions** | 224 x 224 x 3 (RGB) |
| **Normalization** | ImageNet Mean `[0.485, 0.456, 0.406]` & Std `[0.229, 0.224, 0.225]` |
| **Data Augmentation** | Training-only: Horizontal/vertical flip, rotation &plusmn;15&deg;, color jitter |
| **Backbone Architecture** | Torchvision ResNet50 (`ResNet50_Weights.IMAGENET1K_V2`) |
| **Classifier Head** | `nn.Sequential(nn.Dropout(p=0.3), nn.Linear(2048, 8))` |
| **BatchNorm Handling** | Locked in evaluation mode across all phases (ImageNet statistics preserved) |
| **Loss Function** | Class-Weighted Cross-Entropy Loss |
| **Optimizer** | AdamW (Weight Decay: 1e-4) |
| **Phase 1 (Epochs 1-{unfreeze_epoch})** | Backbone frozen; Head trained at `lr={initial_lr}` |
| **Phase 2 (Epochs {unfreeze_epoch + 1}-{num_epochs})** | `layer4` unfrozen at `lr={finetune_lr}`, Head at `lr={initial_lr * 0.2}` |
| **Batch Size** | {batch_size} |
| **Early Stopping** | Patience = {patience} epochs monitored on validation loss |
| **Compute Device** | {device} |

---

## 3. Class-Wise Validation Performance Breakdown

Evaluated strictly on held-out `annotations/validation.csv` ($n = 29$) using the verified checkpoint (`Models/classification/best_resnet50_model.pt`, Epoch {best_epoch}):

| Class ID | Acronym | Full Scientific / Common Name | Precision | Recall | F1-Score | Validation Support ($n$) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
"""
    for idx, cname in enumerate(CLASS_NAMES):
        m = eval_report[cname]
        report_md_content += (
            f"| {idx} | `{SHORT_NAMES[idx]}` | {cname} | "
            f"{m['precision']:.3f} | {m['recall']:.3f} | {m['f1-score']:.3f} | {int(m['support'])} |\n"
        )

    report_md_content += f"""
| - | **Macro Average** | **All 8 Classes** | **{eval_report['macro avg']['precision']:.3f}** | **{eval_report['macro avg']['recall']:.3f}** | **{eval_report['macro avg']['f1-score']:.3f}** | **{len(val_df)}** |
| - | **Weighted Average** | **All 8 Classes** | **{eval_report['weighted avg']['precision']:.3f}** | **{eval_report['weighted avg']['recall']:.3f}** | **{eval_report['weighted avg']['f1-score']:.3f}** | **{len(val_df)}** |

---

## 4. Documentation of the Two Carpophilus dimidiatus Subcategories

Both subcategories are documented separately in this 8-class taxonomy:

| Subcategory | Host Grain | Collection Location | Modality Distribution | Train Count | Val Count | Test Count | Total |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `carpophilius dimidiatus (sap beetle_SAPB)` | Groundnut | Shivamogga | 12 phone, 3 microscopic | 11 | 2 | 2 | 15 |
| `carpophilius dimidiatus (sap beetle_SB)` | Flour | Shivamogga | 16 phone, 4 microscopic | 11 | 6 | 3 | 20 |

---

## 5. Training History Summary

| Epoch | Optimization Phase | Training Loss | Training Acc (%) | Validation Loss | Validation Acc (%) |
| :---: | :--- | :---: | :---: | :---: | :---: |
"""
    for ep, ph, tl, ta, vl, va in zip(
        history["epoch"], history["phase"], history["train_loss"],
        history["train_acc"], history["val_loss"], history["val_acc"]
    ):
        bold = "**" if ep == best_epoch else ""
        report_md_content += f"| {bold}{ep}{bold} | {ph} | {tl:.4f} | {ta:.2f}% | {bold}{vl:.4f}{bold} | {bold}{va:.2f}%{bold} |\n"

    report_md_content += f"""
---

## 6. Visual Artifacts

1. **Learning Curves**: `Output/figures/resnet50_training_curves.png` illustrates training/validation loss and classification accuracy over both optimization phases.
2. **Confusion Matrix**: `Output/figures/resnet50_confusion_matrix.png` provides an 8x8 contingency matrix identifying correct vs confused predictions on the validation set.

---

## 7. Confirmation of Test Set Isolation

- `annotations/test.csv` ($n = 27$ images) was **never read, loaded, or evaluated** during training, checkpoint selection, or validation.
- Test data remains strictly isolated for final benchmark evaluation.
"""

    with open(report_md_path, "w", encoding="utf-8") as f:
        f.write(report_md_content)
    print(f"[REPORT SAVED] Comprehensive Markdown report saved to: {report_md_path}\n")

    return {
        "best_epoch": best_epoch,
        "best_val_loss": best_val_loss,
        "best_ckpt_acc": best_ckpt_acc,
        "peak_val_acc": peak_val_acc,
        "macro_f1": macro_f1,
        "weighted_f1": weighted_f1,
        "checkpoint_path": str(best_weights_path),
        "history_path": str(history_csv_path),
        "report_path": str(report_md_path),
        "curves_path": str(curves_path),
        "cm_path": str(cm_path),
    }


if __name__ == "__main__":
    train_model()
