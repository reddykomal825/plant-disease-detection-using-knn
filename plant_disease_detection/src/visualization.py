from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

def save_dataset_charts(frame: pd.DataFrame, target: str, output_dir: str | Path) -> None:
    out = Path(output_dir); out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 5))
    frame[target].value_counts().plot(kind="bar", ax=ax)
    ax.set_title("Images per class"); ax.set_xlabel("Class"); ax.set_ylabel("Image count")
    fig.tight_layout(); fig.savefig(out/"class_distribution.png", dpi=160); plt.close(fig)
