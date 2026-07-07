"""
Professional Inventory Dashboard
Streamlit + Plotly + TextBlob

Run with:  streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

from utils.sentiment_analysis import enrich_dataframe_with_sentiment

# --------------------------------------------------------------------------
# Page config
# --------------------------------------------------------------------------
st.set_page_config(
    page_title="Inventory Intelligence Dashboard",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------------------------------
# Custom styling
# --------------------------------------------------------------------------
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    div[data-testid="stMetric"] {
        background-color: #161b22;
        border: 1px solid #30363d;
        padding: 15px;
        border-radius: 10px;
    }
    div[data-testid="stMetricLabel"] { font-size: 14px; }
    h1, h2, h3 { font-weight: 700; }
    </style>
""", unsafe_allow_html=True)


# --------------------------------------------------------------------------
# Data loading (cached)
# --------------------------------------------------------------------------
@st.cache_data
def load_data(path="data/inventory_data.csv"):
    df = pd.read_csv(path)
    df["Last Restocked Date"] = pd.to_datetime(df["Last Restocked Date"])
    df["Stock Status"] = df.apply(
        lambda r: "Out of Stock" if r["Stock Quantity"] == 0
        else ("Low Stock" if r["Stock Quantity"] <= r["Reorder Level"] else "Healthy"),
        axis=1
    )
    df = enrich_dataframe_with_sentiment(df, "Customer/Supplier Feedback")
    return df


df = load_data()

# --------------------------------------------------------------------------
# Sidebar filters
# --------------------------------------------------------------------------
st.sidebar.title("📦 Inventory Dashboard")
st.sidebar.markdown("Filter the dataset below:")

categories = st.sidebar.multiselect(
    "Category", options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

suppliers = st.sidebar.multiselect(
    "Supplier", options=sorted(df["Supplier"].unique()),
    default=sorted(df["Supplier"].unique())
)

stock_status = st.sidebar.multiselect(
    "Stock Status", options=["Healthy", "Low Stock", "Out of Stock"],
    default=["Healthy", "Low Stock", "Out of Stock"]
)

price_range = st.sidebar.slider(
    "Unit Price Range (INR)",
    float(df["Unit Price (INR)"].min()),
    float(df["Unit Price (INR)"].max()),
    (float(df["Unit Price (INR)"].min()), float(df["Unit Price (INR)"].max()))
)

filtered_df = df[
    (df["Category"].isin(categories)) &
    (df["Supplier"].isin(suppliers)) &
    (df["Stock Status"].isin(stock_status)) &
    (df["Unit Price (INR)"].between(price_range[0], price_range[1]))
]

st.sidebar.markdown("---")
st.sidebar.caption(f"Showing **{len(filtered_df)}** of {len(df)} SKUs")
st.sidebar.caption(f"Last refreshed: {datetime.now().strftime('%Y-%m-%d %H:%M')}")

# --------------------------------------------------------------------------
# Header
# --------------------------------------------------------------------------
st.title("📦 Inventory Intelligence Dashboard")
st.caption("Real-time stock visibility, reorder alerts, and sentiment-driven supplier insights")

if filtered_df.empty:
    st.warning("No data matches the current filters. Please adjust filters in the sidebar.")
    st.stop()

# --------------------------------------------------------------------------
# KPI Row
# --------------------------------------------------------------------------
total_skus = len(filtered_df)
total_value = filtered_df["Inventory Value (INR)"].sum()
low_stock_count = (filtered_df["Stock Status"] == "Low Stock").sum()
out_of_stock_count = (filtered_df["Stock Status"] == "Out of Stock").sum()
avg_sentiment = filtered_df["Sentiment Polarity"].mean()

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total SKUs", f"{total_skus:,}")
col2.metric("Inventory Value", f"₹{total_value:,.0f}")
col3.metric("Low Stock Items", f"{low_stock_count}", delta=f"-{low_stock_count}" if low_stock_count else "0",
            delta_color="inverse")
col4.metric("Out of Stock", f"{out_of_stock_count}", delta=f"-{out_of_stock_count}" if out_of_stock_count else "0",
            delta_color="inverse")
col5.metric("Avg Feedback Sentiment", f"{avg_sentiment:+.2f}",
            delta="Positive" if avg_sentiment > 0.1 else ("Negative" if avg_sentiment < -0.1 else "Neutral"))

st.markdown("---")

# --------------------------------------------------------------------------
# Tabs
# --------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs(
    ["📊 Stock Overview", "🚨 Reorder Alerts", "💬 Sentiment Analysis", "📄 Raw Data"]
)

# ---------------- TAB 1: Stock Overview ----------------
with tab1:
    c1, c2 = st.columns(2)

    with c1:
        cat_stock = filtered_df.groupby("Category", as_index=False)["Stock Quantity"].sum()
        fig1 = px.bar(
            cat_stock.sort_values("Stock Quantity", ascending=True),
            x="Stock Quantity", y="Category", orientation="h",
            title="Total Stock Quantity by Category",
            color="Stock Quantity", color_continuous_scale="Blues"
        )
        fig1.update_layout(template="plotly_dark", height=420)
        st.plotly_chart(fig1, use_container_width=True)

    with c2:
        val_by_cat = filtered_df.groupby("Category", as_index=False)["Inventory Value (INR)"].sum()
        fig2 = px.treemap(
            val_by_cat, path=["Category"], values="Inventory Value (INR)",
            title="Inventory Value Distribution by Category",
            color="Inventory Value (INR)", color_continuous_scale="Tealgrn"
        )
        fig2.update_layout(template="plotly_dark", height=420)
        st.plotly_chart(fig2, use_container_width=True)

    c3, c4 = st.columns(2)

    with c3:
        status_counts = filtered_df["Stock Status"].value_counts().reset_index()
        status_counts.columns = ["Stock Status", "Count"]
        fig3 = px.pie(
            status_counts, names="Stock Status", values="Count",
            title="Stock Status Breakdown", hole=0.45,
            color="Stock Status",
            color_discrete_map={"Healthy": "#2ecc71", "Low Stock": "#f39c12", "Out of Stock": "#e74c3c"}
        )
        fig3.update_layout(template="plotly_dark", height=400)
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        top_sellers = filtered_df.nlargest(10, "Sales Last 30 Days")[["Product Name", "Sales Last 30 Days"]]
        fig4 = px.bar(
            top_sellers.sort_values("Sales Last 30 Days"),
            x="Sales Last 30 Days", y="Product Name", orientation="h",
            title="Top 10 Best-Selling Products (Last 30 Days)",
            color="Sales Last 30 Days", color_continuous_scale="Purples"
        )
        fig4.update_layout(template="plotly_dark", height=400)
        st.plotly_chart(fig4, use_container_width=True)

    # Scatter: price vs stock, sized by sales
    fig5 = px.scatter(
        filtered_df, x="Unit Price (INR)", y="Stock Quantity",
        size="Sales Last 30 Days", color="Category",
        hover_name="Product Name",
        title="Stock Quantity vs Unit Price (bubble size = sales last 30 days)"
    )
    fig5.update_layout(template="plotly_dark", height=450)
    st.plotly_chart(fig5, use_container_width=True)

# ---------------- TAB 2: Reorder Alerts ----------------
with tab2:
    st.subheader("🚨 Items Requiring Attention")

    alert_df = filtered_df[filtered_df["Stock Status"].isin(["Low Stock", "Out of Stock"])].copy()
    alert_df = alert_df.sort_values("Stock Quantity")

    if alert_df.empty:
        st.success("All items are sufficiently stocked. No reorder alerts at this time.")
    else:
        st.warning(f"{len(alert_df)} item(s) are at or below reorder level.")

        fig6 = px.bar(
            alert_df.head(20),
            x="Product Name", y=["Stock Quantity", "Reorder Level"],
            barmode="group",
            title="Current Stock vs Reorder Level (Top 20 Critical Items)",
            color_discrete_map={"Stock Quantity": "#e74c3c", "Reorder Level": "#3498db"}
        )
        fig6.update_layout(template="plotly_dark", height=450, xaxis_tickangle=-45)
        st.plotly_chart(fig6, use_container_width=True)

        st.dataframe(
            alert_df[[
                "Product ID", "Product Name", "Category", "Supplier",
                "Stock Quantity", "Reorder Level", "Lead Time (Days)",
                "Last Restocked Date", "Stock Status"
            ]],
            use_container_width=True, hide_index=True
        )

        st.download_button(
            "⬇️ Download Reorder List (CSV)",
            alert_df.to_csv(index=False).encode("utf-8"),
            "reorder_alerts.csv", "text/csv"
        )

# ---------------- TAB 3: Sentiment Analysis ----------------
with tab3:
    st.subheader("💬 Supplier & Customer Feedback Sentiment (via TextBlob)")

    c1, c2 = st.columns(2)

    with c1:
        sentiment_counts = filtered_df["Sentiment Label"].value_counts().reset_index()
        sentiment_counts.columns = ["Sentiment", "Count"]
        fig7 = px.pie(
            sentiment_counts, names="Sentiment", values="Count",
            title="Overall Feedback Sentiment Distribution", hole=0.45,
            color="Sentiment",
            color_discrete_map={"Positive": "#2ecc71", "Neutral": "#95a5a6", "Negative": "#e74c3c"}
        )
        fig7.update_layout(template="plotly_dark", height=400)
        st.plotly_chart(fig7, use_container_width=True)

    with c2:
        sentiment_by_cat = filtered_df.groupby("Category", as_index=False)["Sentiment Polarity"].mean()
        fig8 = px.bar(
            sentiment_by_cat.sort_values("Sentiment Polarity"),
            x="Sentiment Polarity", y="Category", orientation="h",
            title="Average Sentiment Polarity by Category",
            color="Sentiment Polarity", color_continuous_scale="RdYlGn"
        )
        fig8.update_layout(template="plotly_dark", height=400)
        st.plotly_chart(fig8, use_container_width=True)

    fig9 = px.bar(
        filtered_df.groupby("Supplier", as_index=False)["Sentiment Polarity"].mean().sort_values("Sentiment Polarity"),
        x="Supplier", y="Sentiment Polarity",
        title="Average Supplier Sentiment Score (Reliability Proxy)",
        color="Sentiment Polarity", color_continuous_scale="RdYlGn"
    )
    fig9.update_layout(template="plotly_dark", height=420)
    st.plotly_chart(fig9, use_container_width=True)

    st.markdown("#### Sample Feedback Entries")
    sentiment_filter = st.selectbox("Filter by sentiment", ["All", "Positive", "Neutral", "Negative"])
    display_df = filtered_df if sentiment_filter == "All" else filtered_df[filtered_df["Sentiment Label"] == sentiment_filter]
    st.dataframe(
        display_df[[
            "Product Name", "Supplier", "Customer/Supplier Feedback",
            "Sentiment Polarity", "Sentiment Subjectivity", "Sentiment Label"
        ]].sort_values("Sentiment Polarity"),
        use_container_width=True, hide_index=True
    )

# ---------------- TAB 4: Raw Data ----------------
with tab4:
    st.subheader("📄 Full Filtered Dataset")
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Download Filtered Data (CSV)",
        filtered_df.to_csv(index=False).encode("utf-8"),
        "filtered_inventory_data.csv", "text/csv"
    )

st.markdown("---")
st.caption("Built with Streamlit, Plotly & TextBlob · Professional Inventory Dashboard")
