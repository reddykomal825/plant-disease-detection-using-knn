"""Convert PlantVillage-style image folders into a reproducible tabular feature CSV.
Expected layout: dataset/raw/<class_name>/*.(jpg|jpeg|png|bmp)
"""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from PIL import Image

ROOT = Path(__file__).resolve().parent

def image_features(path: Path) -> dict:
    image = Image.open(path).convert("RGB").resize((128, 128))
    rgb = np.asarray(image, dtype=np.float32) / 255.0
    hsv = np.asarray(image.convert("HSV"), dtype=np.float32) / 255.0
    gray = np.asarray(image.convert("L"), dtype=np.float32) / 255.0
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    exg = 2 * g - r - b
    return {
        **{f"rgb_{c}_mean": float(rgb[:, :, i].mean()) for i, c in enumerate("rgb")},
        **{f"rgb_{c}_std": float(rgb[:, :, i].std()) for i, c in enumerate("rgb")},
        **{f"hsv_{c}_mean": float(hsv[:, :, i].mean()) for i, c in enumerate("hsv")},
        **{f"hsv_{c}_std": float(hsv[:, :, i].std()) for i, c in enumerate("hsv")},
        "green_pixel_ratio": float(((g > r * 1.05) & (g > b * 1.05)).mean()),
        "excess_green_mean": float(exg.mean()),
        "gray_mean": float(gray.mean()), "gray_std": float(gray.std()),
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "dataset" / "raw")
    parser.add_argument("--output", type=Path, default=ROOT / "dataset" / "plant_features.csv")
    args = parser.parse_args()
    if not args.input.exists():
        raise SystemExit(f"Image directory not found: {args.input}. See dataset/README.md.")
    rows, errors = [], []
    extensions = {".jpg", ".jpeg", ".png", ".bmp"}
    class_root = args.input
    top_dirs = sorted(p for p in class_root.iterdir() if p.is_dir())
    if len(top_dirs) == 1 and any(p.is_dir() for p in top_dirs[0].iterdir()):
        class_root = top_dirs[0]
    for class_dir in sorted(p for p in class_root.iterdir() if p.is_dir()):
        for path in sorted(p for p in class_dir.rglob("*") if p.suffix.lower() in extensions):
            try: rows.append({**image_features(path), "label": class_dir.name})
            except Exception as exc: errors.append((str(path), str(exc)))
    if not rows: raise SystemExit("No readable images found. Expected class-named subfolders with image files.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(args.output, index=False)
    print(f"Saved {len(rows)} image feature rows to {args.output}")
    if errors: print(f"Skipped {len(errors)} unreadable images.")

if __name__ == "__main__":
    main()
