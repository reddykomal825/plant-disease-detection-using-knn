from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

ROOT=Path(__file__).resolve().parent
MODEL=ROOT/"models"/"plant_disease_model.joblib"
DATA=ROOT/"dataset"/"plant_features.csv"
st.set_page_config(page_title="Plant Disease Detection",page_icon="🌿",layout="wide")
st.title("Plant Disease Detection")
st.caption("Decision Tree classification using image-derived colour and grayscale features")
st.warning("Educational prototype only. It does not provide a definitive agricultural diagnosis.")
if not MODEL.exists():
    st.info("Model not trained yet. Follow dataset/README.md, then run extract_features.py and train_model.py.")
    st.stop()
artifact=joblib.load(MODEL); columns=artifact["feature_columns"]; pipeline=artifact["pipeline"]
tab1,tab2,tab3=st.tabs(["Predict","Dataset","Model"])
with tab1:
    st.subheader("Enter extracted leaf features")
    st.caption("This form expects numeric feature values. It does not classify an uploaded photograph.")
    values={}
    defaults={"green_pixel_ratio":0.3,"gray_mean":0.5,"gray_std":0.2}
    for i,col in enumerate(columns):
        values[col]=st.number_input(col,value=float(defaults.get(col,0.0)),format="%.6f",key=f"feature_{i}")
    if st.button("Predict disease class",type="primary"):
        row=pd.DataFrame([{c:values[c] for c in columns}])
        prediction=str(pipeline.predict(row)[0])
        st.success(f"Predicted class: {prediction}")
        probabilities=pipeline.predict_proba(row)[0]
        st.write({"confidence":float(max(probabilities))})
        st.bar_chart(pd.Series(probabilities,index=pipeline.named_steps["classifier"].classes_))
with tab2:
    st.subheader("Dataset overview")
    if DATA.exists():
        df=pd.read_csv(DATA); st.write(f"{len(df)} rows · {len(df.columns)} columns")
        st.dataframe(df.head(25),use_container_width=True)
        st.bar_chart(df["label"].value_counts())
    else: st.info("Run extract_features.py to create dataset/plant_features.csv.")
with tab3:
    st.subheader("Model details")
    st.write("Algorithm: Decision Tree Classifier")
    st.write("Input columns:",columns)
    metrics=ROOT/"reports"/"metrics.json"
    if metrics.exists(): st.json(__import__("json").loads(metrics.read_text()))
    else: st.info("Train the model to generate evaluation metrics.")
