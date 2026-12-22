from pathlib import Path
import argparse, json
import joblib
import pandas as pd
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_selection import SelectFromModel
from sklearn.tree import DecisionTreeClassifier
from src.preprocessing import load_dataset, resolve_target, clean_dataset, split_features_target, build_preprocessor
from src.evaluation import save_evaluation
from src.visualization import save_dataset_charts

ROOT = Path(__file__).resolve().parent

def train(data_path: Path, target_column: str | None = None, test_size: float = .2, random_state: int = 42):
    raw = load_dataset(data_path)
    target = resolve_target(raw, target_column)
    data = clean_dataset(raw, target)
    X, y = split_features_target(data, target)
    if y.value_counts().min() < 2:
        raise ValueError("Each class needs at least two rows for stratified train/test splitting.")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state, stratify=y)
    pipeline = Pipeline([
        ("preprocessor", build_preprocessor(X_train)),
        ("feature_selection", SelectFromModel(DecisionTreeClassifier(random_state=random_state), threshold="mean")),
        ("classifier", DecisionTreeClassifier(random_state=random_state, class_weight="balanced")),
    ])
    folds = min(5, int(y_train.value_counts().min()))
    if folds < 2: raise ValueError("Not enough training examples per class for cross-validation.")
    cv = StratifiedKFold(n_splits=folds, shuffle=True, random_state=random_state)
    params = {"feature_selection__threshold":["mean"], "classifier__criterion":["gini","entropy"],
              "classifier__max_depth":[None,10,20], "classifier__min_samples_split":[2,5],
              "classifier__min_samples_leaf":[1,2]}
    search = GridSearchCV(pipeline, params, cv=cv, scoring="f1_weighted", n_jobs=-1, refit=True)
    search.fit(X_train, y_train)
    best = search.best_estimator_
    predictions = best.predict(X_test)
    (ROOT/"models").mkdir(exist_ok=True)
    joblib.dump({"pipeline":best,"feature_columns":X.columns.tolist(),"target_column":target,
                 "class_labels":sorted(y.astype(str).unique().tolist()),"random_state":random_state},
                ROOT/"models"/"plant_disease_model.joblib")
    (ROOT/"reports").mkdir(exist_ok=True)
    metrics = save_evaluation(y_test, predictions, ROOT/"reports")
    names = best.named_steps["preprocessor"].get_feature_names_out()
    selected = names[best.named_steps["feature_selection"].get_support()]
    importance = best.named_steps["classifier"].feature_importances_
    pd.DataFrame({"feature":selected,"importance":importance}).sort_values("importance",ascending=False).to_csv(ROOT/"reports"/"feature_importance.csv",index=False)
    metrics.update({"best_params":search.best_params_,"best_cv_f1_weighted":float(search.best_score_),
                    "train_rows":int(len(X_train)),"test_rows":int(len(X_test)),
                    "classes":sorted(y.astype(str).unique().tolist()),"feature_columns":X.columns.tolist()})
    (ROOT/"reports"/"metrics.json").write_text(json.dumps(metrics,indent=2),encoding="utf-8")
    save_dataset_charts(data,target,ROOT/"images")
    print(json.dumps({k:v for k,v in metrics.items() if k!="classification_report"},indent=2))
    return metrics

if __name__ == "__main__":
    p=argparse.ArgumentParser(description="Train and evaluate the plant disease Decision Tree.")
    p.add_argument("--data",type=Path,default=ROOT/"dataset"/"plant_features.csv")
    p.add_argument("--target",default=None); p.add_argument("--test-size",type=float,default=.2)
    p.add_argument("--random-state",type=int,default=42); a=p.parse_args()
    train(a.data,a.target,a.test_size,a.random_state)
