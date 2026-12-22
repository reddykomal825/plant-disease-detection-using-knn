from pathlib import Path
import json
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, classification_report, f1_score, precision_score, recall_score, ConfusionMatrixDisplay

def calculate_metrics(y_true, y_pred) -> dict:
    return {"accuracy":float(accuracy_score(y_true,y_pred)),
            "precision_weighted":float(precision_score(y_true,y_pred,average="weighted",zero_division=0)),
            "recall_weighted":float(recall_score(y_true,y_pred,average="weighted",zero_division=0)),
            "f1_weighted":float(f1_score(y_true,y_pred,average="weighted",zero_division=0)),
            "classification_report":classification_report(y_true,y_pred,output_dict=True,zero_division=0)}

def save_evaluation(y_true, y_pred, output_dir: str | Path) -> dict:
    out=Path(output_dir); out.mkdir(parents=True,exist_ok=True)
    metrics=calculate_metrics(y_true,y_pred)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2),encoding="utf-8")
    fig,ax=plt.subplots(figsize=(max(7,len(set(y_true))*.45),max(5,len(set(y_true))*.4)))
    ConfusionMatrixDisplay.from_predictions(y_true,y_pred,xticks_rotation=90,cmap="Blues",ax=ax,colorbar=False)
    fig.tight_layout(); fig.savefig(out/"confusion_matrix.png",dpi=160); plt.close(fig)
    return metrics
