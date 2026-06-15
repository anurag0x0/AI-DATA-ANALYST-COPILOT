import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🎯 Sensitivity Analysis")
st.caption("What-if simulation for churn reduction strategy")

uploaded_file = st.file_uploader("Upload customer churn CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # sliders
    login_boost = st.slider("📈 Increase Login Count %", 0, 100, 20)
    time_boost = st.slider("⏱ Increase Time Spent %", 0, 100, 15)
    inactivity_reduction = st.slider("📉 Reduce Last Active Days %", 0, 100, 30)

    simulated_df = df.copy()

    simulated_df["login_count"] = simulated_df["login_count"] * (1 + login_boost / 100)
    simulated_df["time_spent"] = simulated_df["time_spent"] * (1 + time_boost / 100)
    simulated_df["last_active_days"] = simulated_df["last_active_days"] * (
        1 - inactivity_reduction / 100
    )

    # simple business risk formula
    risk_score = (
        simulated_df["last_active_days"] * 0.5
        - simulated_df["login_count"] * 0.3
        - simulated_df["time_spent"] * 0.2
    )

    predicted_churn = (risk_score > risk_score.mean()).mean() * 100
    baseline_churn = df["churn"].mean() * 100
    improvement = baseline_churn - predicted_churn

    c1, c2, c3 = st.columns(3)
    c1.metric("📉 Current Churn", f"{baseline_churn:.2f}%")
    c2.metric("🎯 Simulated Churn", f"{predicted_churn:.2f}%")
    c3.metric("🚀 Improvement", f"{improvement:.2f}%")

    # chart
    chart_df = pd.DataFrame({
        "Scenario": ["Current", "Simulated"],
        "Churn Rate": [baseline_churn, predicted_churn]
    })

    fig = px.bar(chart_df, x="Scenario", y="Churn Rate", title="What-If Churn Comparison")
    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("👈 Upload CSV first")