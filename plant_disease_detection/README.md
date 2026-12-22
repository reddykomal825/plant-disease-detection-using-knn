# Plant Disease Detection Using Machine Learning and Decision Tree Algorithm

BSc Data Science project. This repository's original Market Basket Analysis README is preserved; this project lives in its own folder.

## Overview
The workflow extracts RGB/HSV/grayscale statistics from labelled leaf images, then trains a scikit-learn Decision Tree. It is an educational tabular-feature classifier, **not** a CNN and does not directly classify raw photographs.

## Setup
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Download the labelled PlantVillage dataset (see [dataset instructions](dataset/README.md)) and place class folders in `dataset/raw/<class_name>/`. Then run:
```bash
python extract_features.py
python train_model.py
streamlit run app.py
```

The training script performs a stratified train/test split, preprocessing and feature selection inside a pipeline, cross-validated hyperparameter search, and held-out evaluation. It saves the fitted model and metrics under `models/` and `reports/`.

No accuracy score is claimed until you run training on the downloaded dataset. Review the report in `reports/project_report.md`.