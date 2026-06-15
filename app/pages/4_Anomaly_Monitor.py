import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🚨 Anomaly Monitor")
st.caption("Advanced business anomaly detection")

uploaded_file = st.file_uploader("Upload customer churn CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # Business anomaly rules
    low_login_users = df[df["login_count"] < 2]
    inactive_users = df[df["last_active_days"] > 15]

    avg_time = df["time_spent"].mean()
    std_time = df["time_spent"].std()

    outliers = df[
        (df["time_spent"] > avg_time + 2 * std_time) |
        (df["time_spent"] < avg_time - 2 * std_time)
    ]

    # KPI cards
    c1, c2, c3 = st.columns(3)
    c1.metric("🔻 Low Login Users", low_login_users.shape[0])
    c2.metric("🚨 Inactive Users", inactive_users.shape[0])
    c3.metric("📉 Time Outliers", outliers.shape[0])

    # Risk table
    st.subheader("🚨 High Risk Users")
    high_risk = df[
        (df["last_active_days"] > 15) &
        (df["login_count"] < 2)
    ]
    st.dataframe(high_risk.head(20))

    # Chart
    st.subheader("📊 Anomaly Trend")
    trend = (
        df.groupby("last_active_days")["user_id"]
        .count()
        .reset_index()
    )

    fig = px.line(
        trend,
        x="last_active_days",
        y="user_id",
        title="User Activity Trend"
    )
    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("👈 Upload customer_churn.csv")