import streamlit as st
from src.loader import load_universal_csv

st.set_page_config(page_title="KPI Dashboard", layout="wide")
st.title("📊 Customer Churn KPI Dashboard")

# Upload CSV
uploaded_file = st.file_uploader("Upload churn CSV", type=["csv"])

if uploaded_file:
    # Universal safe loader
    df = load_universal_csv(uploaded_file)

    # Sidebar filters
    st.sidebar.header("🔍 Filters")
    subscription_options = ["All"] + sorted(
        df["subscription"].dropna().unique().tolist()
    )
    selected_plan = st.sidebar.selectbox(
        "Select Subscription", subscription_options
    )
     # Apply filter
    filtered_df = df.copy()
    if selected_plan != "All":
        filtered_df = filtered_df[
            filtered_df["subscription"] == selected_plan
        ]

    # KPI metrics
    total_users = len(filtered_df)
    churn_rate = round(filtered_df["churn"].mean() * 100, 2)
    active_users = total_users - filtered_df["churn"].sum()
    revenue = filtered_df["monthly_charges"].sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("👥 Total Users", total_users)
    col2.metric("⚠️ Churn Rate", f"{churn_rate}%")
    col3.metric("✅ Active Users", int(active_users))
    col4.metric("💰 Monthly Revenue", f"₹{revenue:,.0f}")

    st.divider()

    # Churn by subscription
    st.subheader("📦 Churn by Subscription")
    churn_by_plan = (
        filtered_df.groupby("subscription")["churn"]
        .mean()
        .mul(100)
        .round(2)
    )
    st.bar_chart(churn_by_plan)

    # Last active analysis
    st.subheader("📅 Last Active Days Analysis")
    last_active_chart = (
        filtered_df.groupby("last_active_days")["churn"]
        .mean()
        .mul(100)
    )
    st.line_chart(last_active_chart)

    # Data preview
    with st.expander("🔎 View Cleaned Dataset"):
        st.dataframe(filtered_df, use_container_width=True)

else:
    st.info("👆 Upload any churn-related CSV file to view KPIs")