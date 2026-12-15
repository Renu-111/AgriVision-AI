"""
Image Preprocessing and Augmentation Pipeline
Research Project: Identification of Different Insect Species Stored in Grain Using AI

Author: Research Team
Workspace Root: agri

Objectives:
1. Load images strictly in read-only mode without modifying the original dataset.
2. Convert all image formats (JPEG, TIFF, PNG) to 3-channel RGB.
3. Resize images to standard model input dimensions (224 x 224).
4. Perform channel-wise pixel normalization using standard ImageNet distribution.
5. Provide training-only data augmentation:
   - Random horizontal and vertical flips
   - Random slight rotation (+/- 15 degrees)
   - Random subtle brightness & contrast adjustments
6. Support both NumPy array (CHW) and Pillow image formats for modular downstream modeling.
"""

import sys
import random
from pathlib import Path
from typing import Union, Tuple, Optional, List, Dict, Any
import numpy as np
from PIL import Image, ImageEnhance

# Add project root to sys.path
CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from Code.utils.paths import get_project_root, get_dataset_root

class InsectImagePreprocessor:
    """
    Standard image preprocessor and augmentor for stored-grain insect classification.
    Ensures input consistency regardless of whether images originate from phone cameras
    or microscope plate scans.
    """

    def __init__(
        self,
        target_size: Tuple[int, int] = (224, 224),
        mean: Tuple[float, float, float] = (0.485, 0.456, 0.406),
        std: Tuple[float, float, float] = (0.229, 0.224, 0.225),
        channel_first: bool = True,
    ):
        self.target_size = target_size
        self.mean = np.array(mean, dtype=np.float32)
        self.std = np.array(std, dtype=np.float32)
        self.channel_first = channel_first

    def apply_data_augmentation(self, img: Image.Image, rng: Optional[random.Random] = None) -> Image.Image:
        """
        Applies stochastic data augmentation strictly intended for the training split:
        - Random Horizontal Flip (50% probability)
        - Random Vertical Flip (50% probability)
        - Random Rotation (+/- 15 degrees)
        - Random Brightness Jitter (0.9 to 1.1 factor)
        - Random Contrast Jitter (0.9 to 1.1 factor)
        """
        r = rng if rng is not None else random

        # 1. Random Horizontal Flip
        if r.random() > 0.5:
            img = img.transpose(Image.FLIP_LEFT_RIGHT)

        # 2. Random Vertical Flip
        if r.random() > 0.5:
            img = img.transpose(Image.FLIP_TOP_BOTTOM)

        # 3. Random Slight Rotation
        angle = r.uniform(-15.0, 15.0)
        img = img.rotate(angle, resample=Image.Resampling.BILINEAR, expand=False)

        # 4. Random Brightness Jitter
        if r.random() > 0.3:
            bright_factor = r.uniform(0.9, 1.1)
            img = ImageEnhance.Brightness(img).enhance(bright_factor)

        # 5. Random Contrast Jitter
        if r.random() > 0.3:
            contrast_factor = r.uniform(0.9, 1.1)
            img = ImageEnhance.Contrast(img).enhance(contrast_factor)

        return img

    def preprocess(
        self,
        image_input: Union[str, Path, Image.Image],
        is_training: bool = False,
        rng: Optional[random.Random] = None
    ) -> np.ndarray:
        """
        Full preprocessing pipeline:
        1. Opens image from path if not already a PIL Image (read-only).
        2. Converts to 3-channel RGB.
        3. Resizes to target_size (224, 224) using high-quality bilinear resampling.
        4. Applies data augmentation if is_training=True.
        5. Normalizes pixel values: (X / 255.0 - mean) / std.
        6. Transposes to (Channels, Height, Width) format if channel_first=True.
        """
        # Step 1: Load image
        if isinstance(image_input, (str, Path)):
            img_path = Path(image_input)
            if not img_path.is_absolute():
                img_path = PROJECT_ROOT / img_path
            if not img_path.exists():
                raise FileNotFoundError(f"Image not found at: {img_path}")
            with Image.open(img_path) as raw_img:
                img = raw_img.copy()
        elif isinstance(image_input, Image.Image):
            img = image_input.copy()
        else:
            raise TypeError(f"Unsupported image input type: {type(image_input)}")

        # Step 2: RGB Conversion
        if img.mode != "RGB":
            img = img.convert("RGB")

        # Step 3: Resize to 224x224
        img = img.resize(self.target_size, resample=Image.Resampling.BILINEAR)

        # Step 4: Training-only augmentation
        if is_training:
            img = self.apply_data_augmentation(img, rng=rng)

        # Step 5: Convert to float32 NumPy array normalized to [0.0, 1.0]
        arr = np.array(img, dtype=np.float32) / 255.0

        # Step 6: Channel-wise standardization: (arr - mean) / std
        normalized = (arr - self.mean) / self.std

        # Step 7: Transpose to (3, 224, 224) for CNN architectures
        if self.channel_first:
            normalized = np.transpose(normalized, (2, 0, 1))

        return normalized


def preprocess_image(
    image_path: Union[str, Path],
    target_size: Tuple[int, int] = (224, 224),
    is_training: bool = False
) -> np.ndarray:
    """Convenience functional interface for preprocessing a single image."""
    preprocessor = InsectImagePreprocessor(target_size=target_size)
    return preprocessor.preprocess(image_path, is_training=is_training)


def test_preprocessing():
    """Validates the preprocessing pipeline on sample dataset images."""
    print("=" * 70)
    print(" STORED-GRAIN INSECT AI RESEARCH: PREPROCESSING TEST")
    print("=" * 70)

    preprocessor = InsectImagePreprocessor(target_size=(224, 224))

    # Test cases: Phone image and Microscopic plate TIFF
    sample_phone = PROJECT_ROOT / "Original Images/Health card/Callosobruchus sp _PB/IMG20261014115840.jpg"
    sample_micro = PROJECT_ROOT / "Original Images/Health card/All species_Microscopic/Callosobruchus sp(PB) D.tif"

    for label, path in [("Phone Camera Photo", sample_phone), ("Microscopic TIFF Plate", sample_micro)]:
        if not path.exists():
            print(f"[SKIP] Sample image not found: {path}")
            continue

        print(f"\nTesting Preprocessing on {label}:")
        print(f"Path: {path.relative_to(PROJECT_ROOT)}")

        # 1. Validation/Inference Preprocessing (Deterministic)
        norm_val = preprocessor.preprocess(path, is_training=False)
        print("  -> Inference Mode:")
        print(f"     Output shape : {norm_val.shape} (Channels, Height, Width)")
        print(f"     Data type    : {norm_val.dtype}")
        print(f"     Value Range  : [{norm_val.min():.3f}, {norm_val.max():.3f}]")
        print(f"     Channel Means: {norm_val.mean(axis=(1, 2)).round(3)}")

        # 2. Training Preprocessing (With Augmentation)
        norm_train = preprocessor.preprocess(path, is_training=True)
        print("  -> Training Mode (with Augmentation):")
        print(f"     Output shape : {norm_train.shape}")
        print(f"     Data type    : {norm_train.dtype}")
        print(f"     Value Range  : [{norm_train.min():.3f}, {norm_train.max():.3f}]")
        print("  -> [PASS] Image successfully preprocessed without modifying source file.")

    print("\n" + "=" * 70)
    print(" PREPROCESSING PIPELINE READY")
    print("=" * 70)


if __name__ == "__main__":
    test_preprocessing()
