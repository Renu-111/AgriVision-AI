# Stored-Grain Insect Species Identification Using AI

Starter project scaffold. The folders and files are prepared; project-specific details and implementation code will be added step by step.

## Project information — fill in later

- Project title:
- Student/researcher name:
- Institution/department:
- Supervisor:
- Dataset source:
- Dataset location on this computer:
- Confirmed insect species/classes:
- Phone-image folder names:
- Microscopic-image folder names:
- Specimen/collection-group identifier (if available):

## Project objectives

1. Classify stored-grain insect images into verified species/classes.
2. Compare phone-camera and microscopic image performance.
3. Develop an object-detection model for images containing multiple insects.
4. Evaluate the models and build a demonstration application.

## Important dataset rules

- Keep the original dataset unchanged inside `Original_Dataset/`.
- Do not treat folder names as biologically verified labels until checked against the source records.
- Keep phone and microscopic modalities identifiable.
- Keep related images of the same specimen or collection group in the same train/validation/test split to reduce data leakage.
- Classification labels and object-detection bounding-box annotations are different tasks.
- Do not begin model training until the inventory and labels have been reviewed.

## Planned workflow

1. Dataset inventory and image-quality checks.
2. Verify species names and map images to labels.
3. Create classification splits and preprocessing pipeline.
4. Train baseline CNN and transfer-learning models.
5. Evaluate phone-only, microscopic-only and combined-image experiments.
6. Annotate selected images with bounding boxes.
7. Train and evaluate YOLO object detection.
8. Build and test the application.

## Setup

Create and activate a virtual environment, then install packages from `requirements.txt`.
Implementation instructions will be added as we progress.

## Project status

- [ ] Confirm local dataset path
- [ ] Inspect folder structure
- [ ] Generate image inventory
- [ ] Verify species taxonomy and labels
- [ ] Verify image modalities
- [ ] Check duplicates and corrupted images
- [ ] Prepare classification dataset
- [ ] Train and evaluate classifier
- [ ] Annotate detection images
- [ ] Train and evaluate detector
- [ ] Build application
