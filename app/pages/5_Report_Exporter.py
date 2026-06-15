import streamlit as st
import pandas as pd

st.title("📄 Report Exporter")
st.caption("Executive-ready export center")

uploaded_file = st.file_uploader("Upload customer churn CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # KPI summary
    churn_rate = round(df["churn"].mean() * 100, 2)
    total_users = df["user_id"].nunique()
    high_risk = df[df["last_active_days"] > 15].shape[0]

    c1, c2, c3 = st.columns(3)
    c1.metric("📉 Churn", f"{churn_rate}%")
    c2.metric("👥 Users", total_users)
    c3.metric("🚨 High Risk", high_risk)

    # CSV Export
    csv_data = df.to_csv(index=False)
    st.download_button(
        "📤 Download CSV Report",
        data=csv_data,
        file_name="customer_churn_report.csv",
        mime="text/csv"
    )

    # TXT executive summary
    report_text = f"""
AI ANALYTICS EXECUTIVE REPORT
============================
Total Users: {total_users}
Churn Rate: {churn_rate}%
High Risk Users: {high_risk}

Recommendations:
1. Focus retention campaign on inactive users
2. Improve onboarding funnel
3. Re-engage premium downgrade users
"""

    st.download_button(
        "📄 Download Executive TXT Report",
        data=report_text,
        file_name="executive_report.txt",
        mime="text/plain"
    )

    st.text_area("📑 Executive Preview", report_text, height=250)

else:
    st.info("👈 Upload customer_churn.csv")