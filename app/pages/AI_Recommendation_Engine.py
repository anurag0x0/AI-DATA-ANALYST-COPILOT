import streamlit as st
import pandas as pd

st.title("🤖 AI Recommendation Engine")
st.caption("Decision intelligence for churn reduction and growth")

uploaded_file = st.file_uploader("Upload customer churn CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    churn_rate = df["churn"].mean() * 100
    inactive_users = df[df["last_active_days"] > 15].shape[0]
    premium_users = df[df["subscription"] == "Premium"].shape[0]
    low_login_users = df[df["login_count"] < 2].shape[0]

    st.subheader("📊 Business Situation")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("📉 Churn", f"{churn_rate:.2f}%")
    c2.metric("🚨 Inactive", inactive_users)
    c3.metric("💎 Premium", premium_users)
    c4.metric("🔻 Low Login", low_login_users)

    st.subheader("🧠 AI Recommendations")

    recommendations = []

    if churn_rate > 50:
        recommendations.append("🚨 High churn detected → launch retention campaign immediately")

    if inactive_users > 100:
        recommendations.append("📩 Large inactive segment → send re-engagement email + push campaign")

    if low_login_users > 100:
        recommendations.append("🎯 Low login users → improve onboarding + feature adoption nudges")

    if premium_users < df.shape[0] * 0.3:
        recommendations.append("💎 Premium share low → run premium upgrade offers")

    if not recommendations:
        recommendations.append("✅ Customer health stable → continue monitoring and optimize engagement")

    for rec in recommendations:
        st.success(rec)

    # Action priority score
    priority_score = len(recommendations) * 25
    st.metric("🔥 Action Priority Score", f"{priority_score}/100")

else:
    st.info("👈 Upload CSV first")