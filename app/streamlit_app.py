import streamlit as st
import pandas as pd
import plotly.express as px
from io import StringIO

st.set_page_config(page_title="AI Data Analyst Copilot", layout="wide")

st.title("🤖 AI Data Analyst Copilot")
st.caption("Premium Power BI style SaaS dashboard • Filters • AI chat • Trend analysis • Export")

# Sidebar filters
st.sidebar.header("🎛 Filters")
uploaded_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # Dynamic filters
    subscription_options = ["All"] + sorted(df["subscription"].dropna().unique().tolist())
    selected_subscription = st.sidebar.selectbox("Subscription", subscription_options)

    churn_filter = st.sidebar.selectbox("Churn", ["All", 0, 1])

    min_days, max_days = int(df["last_active_days"].min()), int(df["last_active_days"].max())
    active_range = st.sidebar.slider("Last Active Days", min_days, max_days, (min_days, max_days))

    filtered_df = df.copy()
    if selected_subscription != "All":
        filtered_df = filtered_df[filtered_df["subscription"] == selected_subscription]
    if churn_filter != "All":
        filtered_df = filtered_df[filtered_df["churn"] == churn_filter]
    filtered_df = filtered_df[
        (filtered_df["last_active_days"] >= active_range[0]) &
        (filtered_df["last_active_days"] <= active_range[1])
    ]

    # KPI cards
    churn_rate = round(filtered_df["churn"].mean() * 100, 2) if len(filtered_df) else 0
    avg_time = round(filtered_df["time_spent"].mean(), 2) if len(filtered_df) else 0
    high_risk = filtered_df[filtered_df["last_active_days"] > 15].shape[0]
    total_users = filtered_df["user_id"].nunique()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("📉 Churn Rate", f"{churn_rate}%")
    c2.metric("⏱ Avg Time", avg_time)
    c3.metric("⚠ High Risk", high_risk)
    c4.metric("👥 Users", total_users)

    # Advanced charts
    st.subheader("📊 Advanced Charts")
    chart1, chart2 = st.columns(2)

    with chart1:
        sub_counts = filtered_df["subscription"].value_counts().reset_index()
        sub_counts.columns = ["subscription", "count"]
        fig_bar = px.bar(sub_counts, x="subscription", y="count", title="Subscription Distribution")
        st.plotly_chart(fig_bar, use_container_width=True)

    with chart2:
        fig_pie = px.pie(sub_counts, names="subscription", values="count", title="Plan Mix")
        st.plotly_chart(fig_pie, use_container_width=True)

    # Trend analysis
    st.subheader("📈 Trend Analysis")
    trend_df = (
        filtered_df.groupby("last_active_days")["churn"]
        .mean()
        .reset_index()
        .sort_values("last_active_days")
    )
    fig_trend = px.line(trend_df, x="last_active_days", y="churn", title="Churn Trend by Inactivity")
    st.plotly_chart(fig_trend, use_container_width=True)

    # AI chat box (rule-based copilot)
    st.subheader("💬 AI Chat Box")
    user_question = st.text_input("Ask your data", placeholder="e.g. Which plan has highest churn?")

    if user_question:
        q = user_question.lower()
        if "highest churn" in q:
            result = filtered_df.groupby("subscription")["churn"].mean().idxmax()
            st.success(f"📌 {result} plan has the highest churn.")
        elif "total users" in q:
            st.success(f"👥 Total users: {total_users}")
        else:
            st.info("I can currently answer churn and user questions. More AI skills coming next.")

    # Export
    st.subheader("📤 Export")
    csv_data = filtered_df.to_csv(index=False)
    st.download_button(
        label="Download filtered data as CSV",
        data=csv_data,
        file_name="filtered_customer_churn.csv",
        mime="text/csv",
    )

else:
    st.info("👈 Upload a CSV from the sidebar to launch the premium dashboard")
