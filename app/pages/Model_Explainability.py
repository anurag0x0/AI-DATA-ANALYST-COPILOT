import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

st.title("🧠 Model Explainability")
st.caption("Feature importance for churn prediction")

uploaded_file = st.file_uploader("Upload customer churn CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    X = df[["login_count", "time_spent", "last_active_days"]]
    y = df["churn"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    importance_df = pd.DataFrame({
        "Feature": X.columns,
        "Importance": model.feature_importances_
    }).sort_values("Importance", ascending=False)

    st.subheader("📊 Feature Importance")
    fig = px.bar(
        importance_df,
        x="Feature",
        y="Importance",
        title="Why users churn"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(importance_df)

else:
    st.info("👈 Upload CSV first")