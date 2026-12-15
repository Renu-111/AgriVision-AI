"""
Stored Grain Insect AI Identification - Streamlit Web Interface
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
import streamlit as st

# Ensure project root is in sys.path
CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Ensure Matplotlib config dir is inside workspace to avoid permission issues
os.environ["MPLCONFIGDIR"] = str(PROJECT_ROOT / "Output" / ".matplotlib")

from app.model_loader import (
    CLASS_NAMES,
    SHORT_NAMES,
    CLASS_INFO,
    NUM_CLASSES,
    get_checkpoint_paths,
    load_model_from_checkpoint,
    predict_insect,
    get_yolo_checkpoint_path,
    load_yolo_model,
    predict_yolo_insects,
)
from Code.data.preprocess_images import InsectImagePreprocessor


# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Stored Grain Insect AI Classifier",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS STYLING ---
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1e3a8a;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        font-size: 1.05rem;
        color: #4b5563;
        margin-bottom: 1.2rem;
    }
    .metric-card {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        padding: 14px;
        margin-bottom: 12px;
    }
    .prediction-banner {
        background-color: #eff6ff;
        border-left: 6px solid #2563eb;
        padding: 16px;
        border-radius: 6px;
        margin-bottom: 16px;
    }
    .disclaimer-box {
        background-color: #fffbeb;
        border: 1px solid #fef3c7;
        border-left: 5px solid #d97706;
        padding: 14px;
        border-radius: 6px;
        font-size: 0.88rem;
        color: #92400e;
        margin-top: 24px;
    }
    .info-box {
        background-color: #f0fdf4;
        border: 1px solid #dcfce7;
        border-left: 5px solid #16a34a;
        padding: 14px;
        border-radius: 6px;
        font-size: 0.88rem;
        color: #166534;
        margin-top: 14px;
    }
</style>
""", unsafe_allow_html=True)


# --- CACHED MODEL LOADING ---
@st.cache_resource(show_spinner=False)
def get_cached_model(model_name: str):
    """Loads and caches model weights in memory for fast interactive inference."""
    model, checkpoint = load_model_from_checkpoint(model_name, device="cpu")
    return model, checkpoint


@st.cache_resource(show_spinner=False)
def get_preprocessor():
    """Initializes the verified image preprocessor."""
    return InsectImagePreprocessor(target_size=(224, 224))


@st.cache_resource(show_spinner=False)
def get_cached_yolo_model():
    """Loads and caches the YOLOv8n 7-class detection model."""
    return load_yolo_model()

def main():
    # Header Section
    st.markdown('<div class="main-title"> Stored Grain Insect AI Identification System</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">A Deep Learning Research Platform for Automated Classification of Stored-Grain Pests</div>', unsafe_allow_html=True)

    # Sidebar: Model and Input Selection
    st.sidebar.header("🕹️ Controls & Navigation")

    analysis_mode = st.sidebar.radio(
        "Select Analysis Mode:",
        [
            "Single Model Inference",
            "Three-Model Comparison Benchmark",
            "YOLOv8n Insect Detection (7-Class)",
        ],
        index=0,
    )

    selected_model_name = "ResNet50"
    yolo_conf_threshold = 0.35
    yolo_agnostic_nms = True
    yolo_max_box_area = 0.15
    if analysis_mode == "Single Model Inference":
        selected_model_name = st.sidebar.selectbox(
            "Select Classification Model:",
            ["ResNet50", "MobileNetV2", "Custom CNN"],
            index=0,
            help="Choose which trained neural network architecture to run.",
        )
    elif analysis_mode == "YOLOv8n Insect Detection (7-Class)":
        yolo_image_mode = st.sidebar.radio(
            "Photograph Type:",
            [
                "Standard Photo (Multiple / Small Insects)",
                "Microscopic Slide (Single Full-Frame Specimen)",
            ],
            index=0,
            help="Standard mode rejects oversized full-image boxes (>15% area) caused by non-insect/grain backgrounds.",
        )
        yolo_max_box_area = 0.15 if yolo_image_mode.startswith("Standard") else 0.85
        yolo_conf_threshold = st.sidebar.slider(
            "Detection Confidence Threshold:",
            min_value=0.15,
            max_value=0.90,
            value=0.35,
            step=0.05,
            help="Minimum confidence score required to display a detected bounding box.",
        )
        yolo_agnostic_nms = st.sidebar.checkbox(
            "Class-Agnostic NMS (recommended)",
            value=True,
            help="Prevents multiple overlapping class boxes on the same insect.",
        )

    st.sidebar.markdown("---")
    st.sidebar.subheader("📷 Image Source")
    input_source = st.sidebar.radio(
        "Choose image input method:",
        ["Upload Image File", "Select Sample Validation Image"],
        index=0,
    )

    image_to_process = None
    image_name = "Uploaded Image"

    if input_source == "Upload Image File":
        uploaded_file = st.sidebar.file_uploader(
            "Upload insect image (JPG, JPEG, PNG):",
            type=["jpg", "jpeg", "png"],
            help="Select an insect image captured from mobile phone or microscope.",
        )
        if uploaded_file is not None:
            try:
                image_to_process = ImageOps.exif_transpose(Image.open(uploaded_file))
                image_name = uploaded_file.name
            except Exception as e:
                st.sidebar.error(f"Error opening uploaded image: {e}")
    else:
        # Load sample images from validation split
        val_csv_path = PROJECT_ROOT / "annotations" / "validation.csv"
        if val_csv_path.exists():
            val_df = pd.read_csv(val_csv_path)
            sample_options = {}
            for _, row in val_df.iterrows():
                label_key = f"{row['species_original']} ({row['image_modality']}) - {Path(row['image_path']).name}"
                sample_options[label_key] = row['image_path']

            chosen_sample = st.sidebar.selectbox(
                "Select a sample validation specimen:",
                options=list(sample_options.keys()),
                index=0,
            )
            rel_path = sample_options[chosen_sample]
            full_sample_path = PROJECT_ROOT / rel_path
            if full_sample_path.exists():
                try:
                    image_to_process = ImageOps.exif_transpose(Image.open(full_sample_path))
                    image_name = full_sample_path.name
                except Exception as e:
                    st.sidebar.error(f"Error reading sample image: {e}")
            else:
                st.sidebar.error(f"Sample path not found: {full_sample_path}")
        else:
            st.sidebar.warning("Validation manifest not found. Please use direct file upload.")

    # Sidebar: Checkpoint Status Overview
    st.sidebar.markdown("---")
    st.sidebar.subheader("📦 Model Checkpoints")
    ckpt_paths = get_checkpoint_paths()
    for mname, mpath in ckpt_paths.items():
        if mpath.exists():
            st.sidebar.success(f"✓ {mname}: Ready ({mpath.stat().st_size / (1024*1024):.1f} MB)")
        else:
            st.sidebar.error(f"✗ {mname}: Missing Checkpoint")
    yolo_ckpt = get_yolo_checkpoint_path()
    if yolo_ckpt.exists():
        st.sidebar.success(f"✓ YOLOv8n (7-Class): Ready ({yolo_ckpt.stat().st_size / (1024*1024):.1f} MB)")
    else:
        st.sidebar.error("✗ YOLOv8n (7-Class): Missing Checkpoint")

    # MAIN CONTENT DISPLAY
    if image_to_process is None:
        st.info("👈 **Get Started**: Upload an image using the sidebar or choose a sample validation image.")

        # Show Experimental Reference Overview
        st.subheader("📚 Experimental Overview & Model Architectures")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("""
            **Experiment 1: Baseline Custom CNN**
            - **Architecture**: 4 Convolutional blocks trained from scratch
            - **Parameters**: ~1.3 Million
            - **Validation Loss**: 2.1508
            - **Best Checkpoint Accuracy**: 6.90% (Peak: 37.93%)
            - **Characteristic**: Baseline benchmark showing underfitting on small datasets.
            """)
        with col2:
            st.markdown("""
            **Experiment 2: MobileNetV2**
            - **Architecture**: Inverted Residuals & Depthwise Convolutions
            - **Parameters**: ~3.5 Million (Pretrained on ImageNet)
            - **Validation Loss**: 2.0626 (Lowest Validation Loss)
            - **Best Checkpoint Accuracy**: 48.28% (Peak: 51.72%)
            - **Characteristic**: Lightweight, highly efficient, well-calibrated probabilities.
            """)
        with col3:
            st.markdown("""
            **Experiment 3: ResNet50**
            - **Architecture**: Deep Residual Learning (Skip Connections)
            - **Parameters**: ~25.6 Million (Pretrained on ImageNet-V2)
            - **Validation Loss**: 2.1152
            - **Best Checkpoint Accuracy**: 51.72% (Peak: 65.52%)
            - **Characteristic**: Highest macro F1 (0.399) and highest peak accuracy.
            """)
        return

    # Process and Predict
    preprocessor = get_preprocessor()

    # Layout: Image Display on Left, Results on Right
    img_col, res_col = st.columns([1, 2], gap="large")

    with img_col:
        st.subheader("🖼️ Input Specimen")
        st.image(image_to_process, caption=f"File: {image_name}", use_container_width=True)
        st.markdown(f"**Image Dimensions**: {image_to_process.size[0]} x {image_to_process.size[1]} px | **Format**: {image_to_process.format or 'RGB'}")
        st.markdown("**Preprocessing Applied**: Resized to $224 \\times 224$, 3-channel RGB, ImageNet normalized ($\mu, \sigma$). **No augmentation** during prediction.")

    with res_col:
        if analysis_mode == "Single Model Inference":
            st.subheader(f"📊 Predictions: {selected_model_name}")

            with st.spinner(f"Running inference with {selected_model_name}..."):
                try:
                    model, ckpt = get_cached_model(selected_model_name)
                    pred_res = predict_insect(model, image_to_process, preprocessor=preprocessor)
                except Exception as e:
                    st.error(f"Prediction failed: {e}")
                    return

            top_pred = pred_res["top_3"][0]
            conf = pred_res["confidence_percentage"]

            # Highlight banner
            banner_html = f"""
            <div class="prediction-banner">
                <span style="font-size: 0.9rem; text-transform: uppercase; letter-spacing: 0.05em; color: #1d4ed8; font-weight: 600;">Top Predicted Species</span>
                <h2 style="margin: 4px 0; color: #1e3a8a;">{top_pred['short_name']}</h2>
                <div style="font-size: 1.1rem; color: #374151;">
                    <strong>Confidence Score:</strong> <span style="color: #2563eb; font-weight: 700;">{conf:.2f}%</span>
                    &nbsp;|&nbsp; <em>Full Taxonomy:</em> <code>{top_pred['class_name']}</code>
                </div>
            </div>
            """
            st.markdown(banner_html, unsafe_allow_html=True)

            # Entomological Information Card
            info = top_pred.get("info", {})
            if info:
                with st.expander("🔬 Entomological Species Profile & Pest Characteristics", expanded=True):
                    ic1, ic2 = st.columns(2)
                    with ic1:
                        st.markdown(f"**Scientific Name**: *{info.get('scientific_name', 'N/A')}*")
                        st.markdown(f"**Common Name**: {info.get('common_name', 'N/A')}")
                    with ic2:
                        st.markdown(f"**Primary Host Grains**: {info.get('host_grain', 'N/A')}")
                        st.markdown(f"**Feeding Habit**: {info.get('feeding_type', 'N/A')}")

            # Top 3 Candidates
            st.markdown("#### 🥇 Top-3 Most Likely Species")
            t1, t2, t3 = st.columns(3)
            for col, candidate in zip([t1, t2, t3], pred_res["top_3"]):
                with col:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div style="font-weight: 600; font-size: 0.95rem; color: #1f2937;">Rank {candidate['rank']}: {candidate['short_name']}</div>
                        <div style="font-size: 1.4rem; font-weight: 700; color: #2563eb; margin: 4px 0;">{candidate['percentage']:.2f}%</div>
                        <div style="font-size: 0.8rem; color: #6b7280;">Class ID: {candidate['class_id']}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    st.progress(candidate["probability"])

            # Probability Distribution Bar Chart
            st.markdown("#### 📈 Complete 8-Class Probability Distribution")
            chart_df = pd.DataFrame(pred_res["all_probabilities"])
            chart_df = chart_df.sort_values(by="probability", ascending=True)

            st.bar_chart(
                chart_df.set_index("short_name")["probability"],
                use_container_width=True,
            )

        elif analysis_mode == "Three-Model Comparison Benchmark":
            # THREE-MODEL COMPARISON BENCHMARK
            st.subheader("⚖️ Three-Model Comparison Benchmark")
            st.markdown("Evaluating the identical input specimen simultaneously across all three trained models:")

            models_to_test = ["Custom CNN", "MobileNetV2", "ResNet50"]
            comparison_results = {}

            with st.spinner("Executing inference across all 3 models..."):
                for mname in models_to_test:
                    try:
                        m, _ = get_cached_model(mname)
                        res = predict_insect(m, image_to_process, preprocessor=preprocessor)
                        comparison_results[mname] = res
                    except Exception as e:
                        st.error(f"Inference failed for {mname}: {e}")

            # Display 3-Column Comparison Cards
            c1, c2, c3 = st.columns(3)
            for col, mname in zip([c1, c2, c3], models_to_test):
                res = comparison_results.get(mname)
                with col:
                    if res:
                        top = res["top_3"][0]
                        st.markdown(f"""
                        <div class="metric-card">
                            <h4 style="margin: 0; color: #1e3a8a;">{mname}</h4>
                            <hr style="margin: 8px 0;"/>
                            <div style="font-size: 0.85rem; color: #6b7280;">Predicted Species:</div>
                            <div style="font-size: 1.15rem; font-weight: 700; color: #111827; margin-bottom: 6px;">{top['short_name']}</div>
                            <div style="font-size: 0.85rem; color: #6b7280;">Confidence:</div>
                            <div style="font-size: 1.35rem; font-weight: 700; color: #2563eb;">{top['percentage']:.2f}%</div>
                            <hr style="margin: 8px 0;"/>
                            <div style="font-size: 0.8rem; color: #4b5563;">
                                <strong>2nd Choice:</strong> {res['top_3'][1]['short_name']} ({res['top_3'][1]['percentage']:.1f}%)<br/>
                                <strong>3rd Choice:</strong> {res['top_3'][2]['short_name']} ({res['top_3'][2]['percentage']:.1f}%)
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

            # Consensus & Divergence Analysis
            top_preds = [comparison_results[m]["top_3"][0]["short_name"] for m in models_to_test if m in comparison_results]
            if len(set(top_preds)) == 1:
                st.success(f"🤝 **Full Model Consensus**: All three models independently predict **{top_preds[0]}** for this specimen.")
            else:
                divergence_list = [f"{m}: {comparison_results[m]['top_3'][0]['short_name']}" for m in models_to_test if m in comparison_results]
                divergence_details = ", ".join(divergence_list)
                st.warning(f"⚠️ **Model Divergence Detected**: The models produce differing top predictions: {divergence_details}. Cross-referencing visual insect features is advised.")

            # Multi-Model Grouped Probability Comparison
            st.markdown("#### 📊 Comparative Probability Distribution Across All Classes")
            comp_rows = []
            for mname in models_to_test:
                if mname in comparison_results:
                    for row in comparison_results[mname]["all_probabilities"]:
                        comp_rows.append({
                            "Model": mname,
                            "Species": row["short_name"],
                            "Probability (%)": row["percentage"],
                        })
            comp_df = pd.DataFrame(comp_rows)
            
        else:
            # YOLOV8N INSECT DETECTION (7-CLASS)
            st.subheader("🎯 YOLOv8n 7-Class Insect Detection")
            st.caption("Preliminary 7-class detector (`PB`, `SB`, `CB`, `STB`, `LGB`, `SZ`, `RFB`; `SAPB` excluded).")

            with st.spinner("Running YOLOv8n insect detection..."):
                try:
                    yolo_model = get_cached_yolo_model()
                    det_res = predict_yolo_insects(
                        yolo_model,
                        image_to_process,
                        conf_threshold=yolo_conf_threshold,
                        agnostic_nms=yolo_agnostic_nms,
                        max_box_area_frac=yolo_max_box_area,
                    )
                except Exception as e:
                    st.error(f"YOLO detection failed: {e}")
                    return

            m1, m2 = st.columns(2)
            with m1:
                st.metric("Total Insects Detected", det_res["total_detections"])
            with m2:
                st.metric("Distinct Species Detected", len(det_res["species_counts"]))

            st.image(
                det_res["annotated_image"],
                caption=f"Detected Bounding Boxes ({det_res['total_detections']} detections @ conf >= {yolo_conf_threshold:.2f})",
                use_container_width=True,
            )

            if det_res.get("filtered_oversized_count", 0) > 0:
                st.warning(
                    f"Suppressed {det_res['filtered_oversized_count']} oversized full-image box(es) "
                    f"(> {int(yolo_max_box_area * 100)}% of image area). "
                    "If this is a single-insect microscopic slide, switch Photograph Type to 'Microscopic Slide' in the sidebar."
                )

            if det_res["detections"]:
                st.markdown("#### 📋 Detected Insects & Confidence Scores")
                det_rows = []
                for d in det_res["detections"]:
                    det_rows.append({
                        "Box #": d["box_id"],
                        "Predicted Species": d["short_name"],
                        "Scientific Name": d["scientific_name"],
                        "Confidence (%)": round(d["confidence_percentage"], 2),
                        "Box Area (%)": d["area_percentage"],
                        "BBox [x1, y1, x2, y2]": str(d["bbox_xyxy"]),
                    })
                st.dataframe(pd.DataFrame(det_rows), use_container_width=True, hide_index=True)

                st.markdown("#### 🔢 Species Count Summary")
                count_df = pd.DataFrame(
                    [{"Species": k, "Detected Count": v} for k, v in det_res["species_counts"].items()]
                )
                st.dataframe(count_df, use_container_width=True, hide_index=True)
            else:
                st.info(
                    "No reliable individual insects detected above the current threshold. "
                    "Non-insect images (e.g., plain grain or background) do not produce forced insect predictions."
                )

    # SCIENTIFIC GUIDANCE & DISCLAIMER NOTICES
    st.markdown("""
    <div class="info-box">
        <strong>💡 Scientific Note: Confidence Score &ne; Classification Accuracy</strong><br/>
        In deep neural networks with softmax output layers, a high probability score (e.g., 90%) indicates that the model's logits strongly favor one class over others in relative terms. It does <strong>not</strong> guarantee biological ground-truth accuracy. Small datasets, lighting variations, microscope artifacts, and close morphological similarities (such as between <em>Carpophilus dimidiatus</em> SAPB and SB) can yield confident yet inaccurate classifications. Checkpoint performance on validation cohorts provides the true empirical measure of reliability.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="disclaimer-box">
        <strong>⚠️ Research Prototype Disclaimer & Regulatory Advisory</strong><br/>
        This artificial intelligence system is an academic research prototype developed strictly for experimental evaluation and screening assistance. It is <strong>not</strong> certified as an autonomous diagnostic tool for regulatory quarantine, grain grading, or commercial certification. Any identification of quarantine or damaging stored-grain pests must be verified by a qualified agricultural entomologist or plant protection specialist using certified taxonomic keys and morphological examination.
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
