import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

st.title("📈 Churn Prediction")
st.caption("ML-powered customer churn risk scoring")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    if "churn" not in df.columns:
        st.error("❌ CSV must contain churn column")
        st.stop()

    df_model = df.copy()

    for col in df_model.select_dtypes(include="object").columns:
        df_model[col] = df_model[col].astype("category").cat.codes

    X = df_model.drop("churn", axis=1)
    y = df_model["churn"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)

    st.metric("🎯 Accuracy", f"{round(acc*100,2)}%")

    df["churn_probability"] = model.predict_proba(X)[:, 1]

    st.subheader("🚨 Top High Risk Users")
    st.dataframe(
        df.sort_values("churn_probability", ascending=False).head(20)
    )

    risk_chart = df["churn_probability"].reset_index()
    fig = px.histogram(risk_chart, x="churn_probability", nbins=20,
                       title="Risk Score Distribution")
    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("👈 Upload CSV to start ML prediction")