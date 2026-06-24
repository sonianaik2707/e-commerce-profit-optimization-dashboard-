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
tab1, tab2, tab3 = st.tabs(["📦 Products", "👥 Customers", "🌍 Geography"])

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

    st.subheader("📌 Insight")
    st.write("""
    - Technology often gives higher profit margins  
    - Furniture may have high sales but lower profit  
    - Discounts can impact profitability strongly  
    """)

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

    st.subheader("📌 Insight")
    st.write("""
    - Corporate customers usually bring higher profit stability  
    - Consumer segment drives volume but not always profit  
    """)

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

    st.subheader("📌 Insight")
    st.write("""
    - Some states generate losses despite high sales  
    - Profit is highly region-dependent  
    """)