import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("📊 E-Commerce Profit Optimization Dashboard")

# ------------------ LOAD DATA ------------------
@st.cache_data
def load_data():
    try:
        return pd.read_csv("superstore.csv", encoding="utf-8")
    except:
        try:
            return pd.read_csv("superstore.csv", encoding="cp1252")
        except:
            return pd.read_csv("superstore.csv", encoding="latin1")

df = load_data()
df["Order Date"] = pd.to_datetime(df["Order Date"])

# ------------------ SIDEBAR FILTERS ------------------
# ------------------ SIDEBAR FILTERS ------------------
st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category))
]

# Monthly data for time series analysis
df["Month_Year"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_data = (
    df.groupby("Month_Year")[["Sales", "Profit"]]
      .sum()
      .reset_index()
)
# ------------------ KPIs ------------------
col1, col2, col3 = st.columns(3)

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
profit_margin = (total_profit / total_sales) * 100

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Profit Margin", f"{profit_margin:.1f}%")

st.divider()

# ------------------ TABS ------------------
tab1, tab2, tab3, tab4 = st.tabs(["📦 Products", "👥 Customers", "🌍 Geography", "📈 Time Series"])
# -------- TAB 1 --------
with tab1:
    cat_data = df.groupby("Category")[["Sales", "Profit"]].sum().reset_index()

    fig1 = px.bar(
        cat_data,
        x="Category",
        y=["Sales", "Profit"],
        barmode="group",
        title="Sales vs Profit by Category"
    )

    st.plotly_chart(fig1, use_container_width=True)

# -------- TAB 2 --------
with tab2:
    seg_data = df.groupby("Segment")[["Sales", "Profit"]].sum().reset_index()

    fig2 = px.bar(
        seg_data,
        x="Segment",
        y=["Sales", "Profit"],
        barmode="group",
        title="Sales vs Profit by Segment"
    )

    st.plotly_chart(fig2, use_container_width=True)

# -------- TAB 3 --------
with tab3:
    state_data = df.groupby("State")["Profit"].sum().reset_index()
    state_data = state_data.sort_values("Profit")

    fig3 = px.bar(
        state_data,
        x="State",
        y="Profit",
        title="Profit by State"
    )

    st.plotly_chart(fig3, use_container_width=True)

# -------- TAB 4 --------
with tab4:

    st.subheader("Monthly Sales Trend")

    fig4 = px.line(
        monthly_data,
        x="Month_Year",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend"
    )

    st.plotly_chart(fig4, use_container_width=True)

    st.subheader("Monthly Profit Trend")

    fig5 = px.line(
        monthly_data,
        x="Month_Year",
        y="Profit",
        markers=True,
        title="Monthly Profit Trend"
    )

    st.plotly_chart(fig5, use_container_width=True)
