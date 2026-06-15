import streamlit as st

st.set_page_config(
    page_title="AI Analytics Decision Platform",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Analytics Decision Platform")
st.subheader("Premium Multi-Page SaaS Dashboard")

st.markdown("""
Welcome to your **AI-powered analytics SaaS platform** 🚀

### 📌 Available Modules
- 📊 KPI Dashboard
- 📈 Churn Prediction
- 🤖 AI SQL Copilot
- 🚨 Anomaly Monitor
- 📄 Report Exporter

👉 Use the **left sidebar navigation** to explore modules.
""")

c1, c2, c3 = st.columns(3)
c1.metric("📉 Churn Focus", "68.3%")
c2.metric("⚠ High Risk Users", "745")
c3.metric("📦 Plans", "3")