import streamlit as st
import pandas as pd

st.title("🤖 AI SQL Copilot")
st.caption("Natural Language → SQL-style analytics insights")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    question = st.text_input(
        "Ask your business question",
        placeholder="e.g. churn by subscription"
    )

    if question:
        q = question.lower()

        if "churn by plan" in q or "churn by subscription" in q:
            result = (
                df.groupby("subscription")["churn"]
                .mean()
                .reset_index()
            )
            st.dataframe(result)

        elif "avg time by plan" in q:
            result = (
                df.groupby("subscription")["time_spent"]
                .mean()
                .reset_index()
            )
            st.dataframe(result)

        elif "inactive users" in q:
            result = df[df["last_active_days"] > 15]
            st.write("🚨 Inactive Users:", result.shape[0])
            st.dataframe(result.head(20))

        elif "premium conversion" in q:
            premium_users = df[df["subscription"] == "Premium"].shape[0]
            total = df.shape[0]
            conversion = round((premium_users / total) * 100, 2)
            st.success(f"📈 Premium Conversion = {conversion}%")

        else:
            st.warning("⚠️ Query not supported yet")

else:
    st.info("Upload customer churn CSV")