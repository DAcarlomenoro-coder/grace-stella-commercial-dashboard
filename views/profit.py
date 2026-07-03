import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from config import FOREST, DARK_SAGE, GOLD, SAGE
from utils import apply_layout, format_table


def render(df):
    profit = df.groupby("category").agg(
        Revenue=("revenue", "sum"), COGS=("cogs", "sum"), Shipping=("shipping_cost", "sum"),
        Marketplace_Fee=("marketplace_fee", "sum"), Ad_Spend=("ad_spend", "sum"), Net_Profit=("net_profit", "sum")
    ).reset_index()

    c1, c2 = st.columns(2)
    with c1:
        fig = px.bar(profit, x="category", y="Net_Profit", title="Net Profit by Category", text_auto=".2s")
        fig.update_traces(marker_color=FOREST)
        fig.update_yaxes(tickprefix="$", tickformat=",.0f")
        st.plotly_chart(apply_layout(fig, 430), width="stretch")
    with c2:
        fig = px.scatter(profit, x="Ad_Spend", y="Net_Profit", size="Revenue", hover_name="category", title="Ad Spend vs Net Profit", custom_data=["Revenue"])
        fig.update_traces(marker_color=GOLD, hovertemplate="<b>%{hovertext}</b><br>Ad Spend: $%{x:,.0f}<br>Net Profit: $%{y:,.0f}<br>Revenue: $%{customdata[0]:,.0f}<extra></extra>")
        fig.update_xaxes(tickprefix="$", tickformat=",.0f")
        fig.update_yaxes(tickprefix="$", tickformat=",.0f")
        st.plotly_chart(apply_layout(fig, 430), width="stretch")

    totals = {
        "Revenue": df["revenue"].sum(), "COGS": -df["cogs"].sum(), "Shipping": -df["shipping_cost"].sum(),
        "Marketplace Fees": -df["marketplace_fee"].sum(), "Ad Spend": -df["ad_spend"].sum(), "Net Profit": df["net_profit"].sum()
    }
    fig = go.Figure(go.Waterfall(
        name="Profit Bridge", orientation="v", measure=["absolute", "relative", "relative", "relative", "relative", "total"],
        x=list(totals.keys()), y=list(totals.values()), connector={"line": {"color": "#A9C5B3"}},
        increasing={"marker": {"color": FOREST}}, decreasing={"marker": {"color": GOLD}}, totals={"marker": {"color": DARK_SAGE}}
    ))
    fig.update_layout(title="Profit Bridge", yaxis=dict(tickprefix="$", tickformat=",.0f"))
    st.plotly_chart(apply_layout(fig, 500), width="stretch")

    st.subheader("Profitability Scorecard")
    st.dataframe(format_table(profit, ["Revenue", "COGS", "Shipping", "Marketplace_Fee", "Ad_Spend", "Net_Profit"]), width="stretch", hide_index=True)
