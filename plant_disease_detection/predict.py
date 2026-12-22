from pathlib import Path
import joblib
import pandas as pd

ROOT=Path(__file__).resolve().parent
MODEL_PATH=ROOT/"models"/"plant_disease_model.joblib"

def load_model(path: str|Path=MODEL_PATH):
    path=Path(path)
    if not path.exists(): raise FileNotFoundError("Trained model not found. Run: python train_model.py")
    return joblib.load(path)

def predict(features: dict,model_path: str|Path=MODEL_PATH)->dict:
    artifact=load_model(model_path); columns=artifact["feature_columns"]
    missing=[c for c in columns if c not in features]
    if missing: raise ValueError(f"Missing required features: {', '.join(missing)}")
    row=pd.DataFrame([{c:features[c] for c in columns}]); pipeline=artifact["pipeline"]
    label=str(pipeline.predict(row)[0])
    result={"prediction":label,"confidence":None,"probabilities":None,"decision_rules":[]}
    pre=pipeline.named_steps["preprocessor"]; selector=pipeline.named_steps["feature_selection"]
    tree=pipeline.named_steps["classifier"]; transformed=selector.transform(pre.transform(row))
    names=pre.get_feature_names_out()[selector.get_support()]
    nodes=tree.decision_path(transformed).indices; leaf=int(tree.apply(transformed)[0])
    for node in nodes:
        if int(node)==leaf: continue
        idx=int(tree.tree_.feature[node]); threshold=float(tree.tree_.threshold[node])
        value=float(transformed[0,idx]); op="<=" if value<=threshold else ">"
        result["decision_rules"].append(f"{names[idx]} = {value:.4f} {op} {threshold:.4f}")
    probs=pipeline.predict_proba(row)[0]
    classes=[str(c) for c in tree.classes_]
    result["confidence"]=float(max(probs)); result["probabilities"]=dict(zip(classes,map(float,probs)))
    return result

if __name__=="__main__":
    import argparse,json
    parser=argparse.ArgumentParser(description="Predict from a JSON object of extracted leaf features.")
    parser.add_argument("features_json"); args=parser.parse_args()
    print(json.dumps(predict(json.loads(args.features_json)),indent=2))
