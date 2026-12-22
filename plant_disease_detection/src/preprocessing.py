from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

TARGET_CANDIDATES=("label","disease","class","target")

def load_dataset(path: str | Path) -> pd.DataFrame:
    path=Path(path)
    if not path.exists(): raise FileNotFoundError(f"Dataset not found: {path}. Run extract_features.py first.")
    if path.suffix.lower()!=".csv": raise ValueError("The training dataset must be a CSV file.")
    frame=pd.read_csv(path)
    if frame.empty: raise ValueError("Dataset is empty.")
    return frame

def resolve_target(frame: pd.DataFrame,target_column: str|None=None)->str:
    if target_column:
        if target_column not in frame.columns: raise ValueError(f"Target column '{target_column}' is not present.")
        return target_column
    for name in TARGET_CANDIDATES:
        if name in frame.columns: return name
    raise ValueError(f"Could not identify target column. Expected one of: {TARGET_CANDIDATES}")

def clean_dataset(frame: pd.DataFrame,target_column: str)->pd.DataFrame:
    data=frame.copy(); data.columns=[str(c).strip() for c in data.columns]
    data=data.drop_duplicates().dropna(subset=[target_column])
    data[target_column]=data[target_column].astype(str).str.strip()
    data=data[data[target_column]!=""]
    if data[target_column].nunique()<2: raise ValueError("At least two target classes are required.")
    return data

def build_preprocessor(X: pd.DataFrame)->ColumnTransformer:
    numeric=X.select_dtypes(include="number").columns.tolist()
    categorical=[c for c in X.columns if c not in numeric]
    transformers=[]
    if numeric: transformers.append(("numeric",Pipeline([("imputer",SimpleImputer(strategy="median"))]),numeric))
    if categorical:
        transformers.append(("categorical",Pipeline([("imputer",SimpleImputer(strategy="most_frequent")),
                             ("onehot",OneHotEncoder(handle_unknown="ignore"))]),categorical))
    if not transformers: raise ValueError("No usable feature columns were found.")
    return ColumnTransformer(transformers=transformers,remainder="drop")

def split_features_target(frame: pd.DataFrame,target_column: str):
    X=frame.drop(columns=[target_column]); y=frame[target_column]
    if X.shape[1]==0: raise ValueError("No feature columns remain after separating the target.")
    return X,y
