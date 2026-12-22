# Dataset instructions

Use the labelled PlantVillage leaf image dataset. One distribution is https://www.kaggle.com/datasets/emmarex/plantdisease . Review the host's licence and download terms.

1. Download and extract the dataset.
2. Put class folders under `dataset/raw/<class_name>/`.
3. Run `python extract_features.py` from this project folder.

The extractor writes `dataset/plant_features.csv`. Each row represents an image; the folder name becomes the label. Extracted features include RGB/HSV channel means and standard deviations, green-pixel ratio, excess-green mean, and grayscale mean/std.

This project classifies image-derived tabular features, not raw images with a CNN. No accuracy figure is claimed until training is run. Random splits may overestimate performance when near-duplicate images occur; grouped/source-aware evaluation is preferable when provenance is available.
