import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Customer Support Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# Load Data
# --------------------------------------------------
@st.cache_data
def load_data():
    return pd.read_csv("data/customer_tickets.csv")

df = load_data()

# --------------------------------------------------
# Dashboard Title
# --------------------------------------------------
st.title("📊 Customer Support Analytics Dashboard")
st.markdown("Interactive dashboard for analyzing customer support tickets.")

# --------------------------------------------------
# Sidebar Filters
# --------------------------------------------------
st.sidebar.header("Filters")

selected_region = st.sidebar.multiselect(
    "Region",
    options=sorted(df["region"].dropna().unique()),
    default=sorted(df["region"].dropna().unique())
)

selected_priority = st.sidebar.multiselect(
    "Priority",
    options=sorted(df["priority"].dropna().unique()),
    default=sorted(df["priority"].dropna().unique())
)

selected_channel = st.sidebar.multiselect(
    "Channel",
    options=sorted(df["channel"].dropna().unique()),
    default=sorted(df["channel"].dropna().unique())
)

filtered_df = df[
    (df["region"].isin(selected_region)) &
    (df["priority"].isin(selected_priority)) &
    (df["channel"].isin(selected_channel))
]

# --------------------------------------------------
# KPI Cards
# --------------------------------------------------
st.subheader("📌 Key Metrics")


col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Tickets", len(filtered_df))
col2.metric("Customers", filtered_df["customer_id"].nunique())
col3.metric("Agents", filtered_df["agent_id"].nunique())
col4.metric("Average CSAT", round(filtered_df["csat_score"].mean(), 2))

sla_rate = (filtered_df["sla_breached"] == "Yes").mean() * 100

col5.metric("SLA Breach Rate", f"{sla_rate:.1f}%")

# --------------------------------------------------
# Row 1
# --------------------------------------------------
col1, col2 = st.columns(2)

with col1:
    status_counts = filtered_df["status"].value_counts()

    fig = px.bar(
        x=status_counts.index,
        y=status_counts.values,
        labels={"x": "Status", "y": "Tickets"},
        title="Ticket Status Distribution",
        color=status_counts.index
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.pie(
        filtered_df,
        names="channel",
        title="Support Channel Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Row 2
# --------------------------------------------------
col3, col4 = st.columns(2)

with col3:
    category_counts = filtered_df["category"].value_counts()

    fig = px.bar(
        x=category_counts.index,
        y=category_counts.values,
        labels={"x": "Category", "y": "Tickets"},
        title="Ticket Category Distribution",
        color=category_counts.index
    )

    st.plotly_chart(fig, use_container_width=True)

with col4:
    priority_counts = filtered_df["priority"].value_counts()

    fig = px.bar(
        x=priority_counts.index,
        y=priority_counts.values,
        labels={"x": "Priority", "y": "Tickets"},
        title="Priority Distribution",
        color=priority_counts.index
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Row 3
# --------------------------------------------------
col5, col6 = st.columns(2)

with col5:
    resolution = (
        filtered_df.groupby("priority")["resolution_time_hours"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        resolution,
        x="priority",
        y="resolution_time_hours",
        title="Average Resolution Time by Priority",
        color="priority"
    )

    st.plotly_chart(fig, use_container_width=True)

with col6:
    csat = (
        filtered_df.groupby("channel")["csat_score"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        csat,
        x="channel",
        y="csat_score",
        title="Average CSAT by Channel",
        color="channel"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Region Distribution
# --------------------------------------------------
st.subheader("🌍 Region-wise Tickets")

region_counts = filtered_df["region"].value_counts()

fig = px.bar(
    x=region_counts.index,
    y=region_counts.values,
    labels={"x": "Region", "y": "Tickets"},
    title="Region Distribution",
    color=region_counts.index
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# SLA Breach
# --------------------------------------------------
if "sla_breached" in filtered_df.columns:
    st.subheader("🚨 SLA Breach Distribution")

    fig = px.pie(
        filtered_df,
        names="sla_breached",
        title="SLA Breached"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Dataset Preview
# --------------------------------------------------
st.subheader("📄 Dataset Preview")
st.dataframe(filtered_df)


# --------------------------------------------------
# SLA Breach Rate by Category
# --------------------------------------------------

st.subheader("🚨 SLA Breach Rate by Category")

temp_df = filtered_df.copy()

temp_df["sla_breached_num"] = temp_df["sla_breached"].map({
    "Yes": 1,
    "No": 0
})

sla_category = (
    temp_df.groupby("category")["sla_breached_num"]
    .mean()
    .reset_index()
)

sla_category["sla_breached_num"] *= 100

fig = px.bar(
    sla_category,
    x="category",
    y="sla_breached_num",
    color="category",
    title="SLA Breach Rate by Category",
    labels={
        "category": "Category",
        "sla_breached_num": "SLA Breach Rate (%)"
    }
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# SLA Breach Rate by Region
# --------------------------------------------------

st.subheader("🌍 SLA Breach Rate by Region")

sla_region = (
    temp_df.groupby("region")["sla_breached_num"]
    .mean()
    .reset_index()
)

sla_region["sla_breached_num"] *= 100

fig = px.bar(
    sla_region,
    x="region",
    y="sla_breached_num",
    color="region",
    title="SLA Breach Rate by Region",
    labels={
        "region": "Region",
        "sla_breached_num": "SLA Breach Rate (%)"
    }
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Agent Performance
# --------------------------------------------------

st.subheader("👨‍💼 Agent Performance")

agent_perf = (
    filtered_df.groupby("agent_id")["resolution_time_hours"]
    .mean()
    .reset_index()
    .sort_values(by="resolution_time_hours")
)

fig = px.bar(
    agent_perf,
    x="agent_id",
    y="resolution_time_hours",
    color="resolution_time_hours",
    title="Average Resolution Time by Agent",
    labels={
        "agent_id": "Agent",
        "resolution_time_hours": "Average Resolution Time (Hours)"
    }
)

st.plotly_chart(fig, use_container_width=True)