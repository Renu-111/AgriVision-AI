"""
Model Loading and Inference Module for Stored Grain Insect AI Interface
Research Project: Identification of Different Insect Species Stored in Grain Using AI

Author: Research Team
Workspace Root: agri
"""

import sys
import os
from pathlib import Path
from typing import Dict, Tuple, List, Optional, Any
import numpy as np
import pandas as pd
from PIL import Image, ImageOps
import cv2
import torch
import torch.nn as nn
import torchvision.models as models

# Ensure project root is in sys.path
CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from Code.data.preprocess_images import InsectImagePreprocessor
from Code.classification.train_cnn import build_cnn_model
from Code.classification.train_mobilenet import build_mobilenet_model
from Code.classification.train_resnet import build_resnet_model, freeze_batchnorm_layers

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

SHORT_NAMES: List[str] = [
    "Pulse Beetle (PB)",
    "Sap Beetle (SAPB - Groundnut)",
    "Sap Beetle (SB - Flour)",
    "Cigarette Beetle (CB)",
    "Sawtooth Beetle (STB)",
    "Lesser Grain Borer (LGB)",
    "Maize Weevil (SZ)",
    "Rust Red Flour Beetle (RFB)",
]

CLASS_INFO: Dict[int, Dict[str, str]] = {
    0: {
        "scientific_name": "Callosobruchus sp.",
        "common_name": "Pulse Beetle (PB)",
        "host_grain": "Pulses, Chickpea, Cowpea, Mung bean",
        "feeding_type": "Primary internal feeder (larvae develop inside pulse seeds)",
    },
    1: {
        "scientific_name": "Carpophilus dimidiatus (Fabricius)",
        "common_name": "Corn Sap Beetle (SAPB)",
        "host_grain": "Groundnut, Dried fruit, Broken grains",
        "feeding_type": "Secondary feeder / Saprophytic storage pest",
    },
    2: {
        "scientific_name": "Carpophilus dimidiatus (Fabricius)",
        "common_name": "Corn Sap Beetle (SB)",
        "host_grain": "Milled flour, Grain dust",
        "feeding_type": "Secondary feeder / Storage batch subtype",
    },
    3: {
        "scientific_name": "Lasioderma serricorne (Fabricius)",
        "common_name": "Cigarette Beetle (CB)",
        "host_grain": "Processed grains, Spices, Tobacco, Dried fruit",
        "feeding_type": "Generalist secondary feeder",
    },
    4: {
        "scientific_name": "Oryzaephilus surinamensis (Linnaeus)",
        "common_name": "Sawtoothed Grain Beetle (STB)",
        "host_grain": "Broken cereals, Flour, Oilseeds, Animal feed",
        "feeding_type": "Secondary pest incapable of attacking sound whole grain",
    },
    5: {
        "scientific_name": "Rhyzopertha dominica (Fabricius)",
        "common_name": "Lesser Grain Borer (LGB)",
        "host_grain": "Sound wheat, Maize, Barley, Rice, Sorghum",
        "feeding_type": "Primary destructive internal borer with powerful mandibles",
    },
    6: {
        "scientific_name": "Sitophilus sp.",
        "common_name": "Maize / Grain Weevil (SZ)",
        "host_grain": "Whole maize, Wheat, Unmilled rice",
        "feeding_type": "Primary snout-weevil internal feeder (oviposits inside grain kernels)",
    },
    7: {
        "scientific_name": "Tribolium sp.",
        "common_name": "Rust Red Flour Beetle (RFB)",
        "host_grain": "Wheat flour, Broken grain, Bran, Germ",
        "feeding_type": "Major secondary feeder in flour mills and warehouses",
    },
}

CLASS_TO_IDX: Dict[str, int] = {name: idx for idx, name in enumerate(CLASS_NAMES)}
NUM_CLASSES: int = len(CLASS_NAMES)

def get_checkpoint_paths() -> Dict[str, Path]:
    """Returns canonical paths for all three experiment checkpoints."""
    models_dir = PROJECT_ROOT / "Models" / "classification"
    return {
        "Custom CNN": models_dir / "best_cnn_model.pt",
        "MobileNetV2": models_dir / "best_mobilenetv2_model.pt",
        "ResNet50": models_dir / "best_resnet50_model.pt",
    }

def load_model_from_checkpoint(model_name: str, device: str = "cpu") -> Tuple[nn.Module, Dict[str, Any]]:
    """
    Strictly reconstructs the training architecture and loads weights from checkpoint.
    Returns (model, checkpoint_dict).
    """
    ckpt_paths = get_checkpoint_paths()
    if model_name not in ckpt_paths:
        raise ValueError(f"Unknown model name: {model_name}. Supported: {list(ckpt_paths.keys())}")

    ckpt_path = ckpt_paths[model_name]
    if not ckpt_path.exists():
        raise FileNotFoundError(f"Model checkpoint not found at: {ckpt_path}")

    target_device = torch.device(device)
    checkpoint = torch.load(ckpt_path, map_location=target_device)

    if model_name == "Custom CNN":
        model = build_cnn_model()
        model.load_state_dict(checkpoint["model_state_dict"])
    elif model_name == "MobileNetV2":
        model = build_mobilenet_model(num_classes=NUM_CLASSES, freeze_features=False)
        model.load_state_dict(checkpoint["model_state_dict"])
    elif model_name == "ResNet50":
        model = build_resnet_model(num_classes=NUM_CLASSES, freeze_backbone=False)
        model.load_state_dict(checkpoint["model_state_dict"])
        freeze_batchnorm_layers(model)

    model.to(target_device)
    model.eval()
    return model, checkpoint


def predict_insect(
    model: nn.Module,
    image_input: Any,
    preprocessor: Optional[InsectImagePreprocessor] = None,
    device: str = "cpu"
) -> Dict[str, Any]:
    """
    Runs model inference without data augmentation (is_training=False).
    Computes class probabilities, top-3 predictions, entropy, and predicted class index.
    """
    if preprocessor is None:
        preprocessor = InsectImagePreprocessor(target_size=(224, 224))

    # Preprocess image strictly in inference mode (no augmentation)
    img_array = preprocessor.preprocess(image_input, is_training=False)
    tensor = torch.from_numpy(img_array).unsqueeze(0).to(torch.device(device))

    with torch.no_grad():
        logits = model(tensor)
        probs = torch.softmax(logits, dim=1).cpu().numpy()[0]

    # Verify probability distribution integrity
    prob_sum = float(np.sum(probs))
    assert np.isclose(prob_sum, 1.0, atol=1e-3), f"Probabilities do not sum to 1.0: {prob_sum}"

    pred_idx = int(np.argmax(probs))
    pred_prob = float(probs[pred_idx])

    # Sort class indices by descending probability
    sorted_indices = np.argsort(probs)[::-1]
    top_3 = []
    for rank, idx in enumerate(sorted_indices[:3], 1):
        top_3.append({
            "rank": rank,
            "class_id": int(idx),
            "class_name": CLASS_NAMES[idx],
            "short_name": SHORT_NAMES[idx],
            "probability": float(probs[idx]),
            "percentage": float(probs[idx] * 100.0),
            "info": CLASS_INFO.get(int(idx), {}),
        })

    # All 8 probabilities formatted
    all_probs = []
    for idx, (cname, sname, p) in enumerate(zip(CLASS_NAMES, SHORT_NAMES, probs)):
        all_probs.append({
            "class_id": idx,
            "short_name": sname,
            "class_name": cname,
            "probability": float(p),
            "percentage": float(p * 100.0),
        })

    return {
        "predicted_class_id": pred_idx,
        "predicted_class_name": CLASS_NAMES[pred_idx],
        "predicted_short_name": SHORT_NAMES[pred_idx],
        "confidence": pred_prob,
        "confidence_percentage": pred_prob * 100.0,
        "top_3": top_3,
        "all_probabilities": all_probs,
        "raw_probabilities": probs,
        "info": CLASS_INFO.get(pred_idx, {}),
    }

# --- YOLOV8N 7-CLASS OBJECT DETECTION SUPPORT ---
YOLO_CLASS_NAMES: List[str] = [
    "Callosobruchus sp (pulse beetle_PB)",
    "carpophilius dimidiatus (sap beetle_SB)",
    "Lasioderma serricorne (cigarette beetle_CB)",
    "Oryzaephilus surinamensis (saw tooth beetle_STB)",
    "Rhyzopertha dominica (lesser grain borer_LGB)",
    "Sitophilus sp (maize weevil_SZ)",
    "Tribolium sp (rust red flour beetle_RFB)",
]

YOLO_SHORT_NAMES: List[str] = [
    "Pulse Beetle (PB)",
    "Sap Beetle (SB)",
    "Cigarette Beetle (CB)",
    "Sawtooth Beetle (STB)",
    "Lesser Grain Borer (LGB)",
    "Maize Weevil (SZ)",
    "Rust Red Flour Beetle (RFB)",
]

# Maps 7-class YOLO ID (0-6) to 8-class CLASS_INFO key (0,2,3,4,5,6,7)
YOLO_TO_INFO_IDX: Dict[int, int] = {0: 0, 1: 2, 2: 3, 3: 4, 4: 5, 5: 6, 6: 7}


def get_yolo_checkpoint_path() -> Path:
    """Returns canonical path for the selected YOLOv8n 7-class checkpoint."""
    return PROJECT_ROOT / "Runs" / "detect" / "yolo_7class_pilot" / "weights" / "best.pt"


def load_yolo_model(checkpoint_path: Optional[Path] = None):
    """Loads the YOLOv8n detection model from checkpoint."""
    os.environ["YOLO_CONFIG_DIR"] = str(PROJECT_ROOT / ".yolo")
    from ultralytics import YOLO

    ckpt = checkpoint_path or get_yolo_checkpoint_path()
    if not ckpt.exists():
        raise FileNotFoundError(f"YOLO checkpoint not found at: {ckpt}")
    return YOLO(str(ckpt))


def predict_yolo_insects(
    yolo_model: Any,
    image_input: Any,
    conf_threshold: float = 0.35,
    iou_threshold: float = 0.45,
    agnostic_nms: bool = True,
    max_box_area_frac: float = 0.15,
) -> Dict[str, Any]:
    """
    Runs YOLOv8n object detection on a PIL image or path.
    Applies EXIF orientation normalization, filters oversized full-image boxes,
    and renders tight individual bounding boxes in the exact image coordinates.
    """
    if isinstance(image_input, (str, Path)):
        pil_img = Image.open(image_input)
    elif isinstance(image_input, Image.Image):
        pil_img = image_input
    else:
        pil_img = Image.fromarray(np.asarray(image_input))

    pil_img = ImageOps.exif_transpose(pil_img).convert("RGB")
    img_w, img_h = pil_img.size
    img_area = float(max(1, img_w * img_h))

    results = yolo_model.predict(
        source=pil_img,
        imgsz=640,
        conf=float(conf_threshold),
        iou=float(iou_threshold),
        agnostic_nms=bool(agnostic_nms),
        device="cpu",
        verbose=False,
    )
    res = results[0]

    # Render only accepted boxes onto an RGB copy of pil_img in exact (img_w, img_h) coordinates
    canvas_bgr = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
    box_thickness = max(2, int(min(img_w, img_h) / 350))
    font_scale = max(0.5, min(img_w, img_h) / 1400.0)
    font_thickness = max(1, int(box_thickness * 0.7))

    PALETTE = [
        (34, 197, 94),    # 0: PB
        (249, 115, 22),   # 1: SB
        (168, 85, 247),   # 2: CB
        (6, 182, 212),    # 3: STB
        (59, 130, 246),   # 4: LGB
        (239, 68, 68),    # 5: SZ
        (236, 72, 153),   # 6: RFB
    ]

    detections: List[Dict[str, Any]] = []
    species_counts: Dict[str, int] = {}
    filtered_oversized_count = 0

    if res.boxes is not None and len(res.boxes) > 0:
        for box in res.boxes:
            cid = int(box.cls.item())
            conf = float(box.conf.item())
            x1, y1, x2, y2 = [float(v) for v in box.xyxy[0].tolist()]
            x1 = max(0.0, min(float(img_w - 1), x1))
            y1 = max(0.0, min(float(img_h - 1), y1))
            x2 = max(0.0, min(float(img_w - 1), x2))
            y2 = max(0.0, min(float(img_h - 1), y2))

            bw = max(0.0, x2 - x1)
            bh = max(0.0, y2 - y1)
            if bw <= 1.0 or bh <= 1.0:
                continue

            area_frac = (bw * bh) / img_area
            if area_frac > float(max_box_area_frac):
                filtered_oversized_count += 1
                continue

            box_idx = len(detections) + 1
            short_name = YOLO_SHORT_NAMES[cid] if 0 <= cid < len(YOLO_SHORT_NAMES) else f"Class {cid}"
            full_name = YOLO_CLASS_NAMES[cid] if 0 <= cid < len(YOLO_CLASS_NAMES) else str(cid)
            info = CLASS_INFO.get(YOLO_TO_INFO_IDX.get(cid, -1), {})

            # Draw individual tight bounding box and label
            rgb_col = PALETTE[cid % len(PALETTE)]
            bgr_col = (rgb_col[2], rgb_col[1], rgb_col[0])
            ix1, iy1, ix2, iy2 = int(round(x1)), int(round(y1)), int(round(x2)), int(round(y2))
            cv2.rectangle(canvas_bgr, (ix1, iy1), (ix2, iy2), bgr_col, box_thickness)

            label_text = f"#{box_idx} {short_name} {conf * 100:.0f}%"
            (tw, th), baseline = cv2.getTextSize(label_text, cv2.FONT_HERSHEY_SIMPLEX, font_scale, font_thickness)
            ty1 = max(0, iy1 - th - baseline - 6)
            cv2.rectangle(canvas_bgr, (ix1, ty1), (min(img_w - 1, ix1 + tw + 6), iy1), bgr_col, -1)
            cv2.putText(
                canvas_bgr,
                label_text,
                (ix1 + 3, max(th + 2, iy1 - baseline - 3)),
                cv2.FONT_HERSHEY_SIMPLEX,
                font_scale,
                (255, 255, 255),
                font_thickness,
                cv2.LINE_AA,
            )

            species_counts[short_name] = species_counts.get(short_name, 0) + 1
            detections.append({
                "box_id": box_idx,
                "class_id": cid,
                "short_name": short_name,
                "class_name": full_name,
                "scientific_name": info.get("scientific_name", "N/A"),
                "confidence": conf,
                "confidence_percentage": conf * 100.0,
                "bbox_xyxy": [round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1)],
                "area_percentage": round(area_frac * 100.0, 2),
            })

    annotated_pil = Image.fromarray(cv2.cvtColor(canvas_bgr, cv2.COLOR_BGR2RGB))

    return {
        "annotated_image": annotated_pil,
        "detections": detections,
        "species_counts": species_counts,
        "total_detections": len(detections),
        "filtered_oversized_count": filtered_oversized_count,
        "image_size": (img_w, img_h),
    }
