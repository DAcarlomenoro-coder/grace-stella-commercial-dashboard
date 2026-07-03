import streamlit as st
import plotly.express as px
from config import FOREST, DARK_SAGE, GOLD
from utils import apply_layout, format_table


def render(df):
    product = df.groupby("product").agg(
        Revenue=("revenue", "sum"), Gross_Profit=("gross_profit", "sum"),
        Net_Profit=("net_profit", "sum"), Units=("quantity", "sum"), Margin=("gross_margin_pct", "mean")
    ).sort_values("Revenue", ascending=False).head(15).reset_index()

    fig = px.bar(product.sort_values("Revenue"), x="Revenue", y="product", orientation="h", title="Top Products by Revenue", text_auto=".2s")
    fig.update_traces(marker_color=FOREST)
    fig.update_xaxes(tickprefix="$", tickformat=",.0f")
    st.plotly_chart(apply_layout(fig, 540), width="stretch")

    c1, c2 = st.columns(2)
    with c1:
        category = df.groupby("category").agg(Revenue=("revenue", "sum"), Margin=("gross_margin_pct", "mean")).reset_index()
        fig = px.bar(category, x="category", y="Revenue", title="Revenue by Category", text_auto=".2s")
        fig.update_traces(marker_color=DARK_SAGE)
        fig.update_yaxes(tickprefix="$", tickformat=",.0f")
        st.plotly_chart(apply_layout(fig, 420), width="stretch")
    with c2:
        margin = product.sort_values("Margin", ascending=False).head(10)
        fig = px.bar(margin.sort_values("Margin"), x="Margin", y="product", orientation="h", title="Highest Margin Products", text_auto=".1f")
        fig.update_traces(marker_color=GOLD)
        fig.update_xaxes(ticksuffix="%")
        st.plotly_chart(apply_layout(fig, 420), width="stretch")

    st.subheader("Product Scorecard")
    st.dataframe(format_table(product, ["Revenue", "Gross_Profit", "Net_Profit"], ["Margin"], ["Units"]), width="stretch", hide_index=True)
