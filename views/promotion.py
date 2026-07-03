import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from config import FOREST, DARK_SAGE, GOLD
from utils import apply_layout, format_table


def render(df):
    promo = df.groupby("promotion").agg(
        Revenue=("revenue", "sum"), Gross_Profit=("gross_profit", "sum"), Net_Profit=("net_profit", "sum"),
        Margin=("gross_margin_pct", "mean"), Ad_Spend=("ad_spend", "sum"), Orders=("order_id", "nunique")
    ).reset_index()
    promo["ROI %"] = promo.apply(lambda r: (r["Net_Profit"] / r["Ad_Spend"] * 100) if r["Ad_Spend"] else 0, axis=1)

    fig = go.Figure()
    fig.add_bar(x=promo["promotion"], y=promo["Revenue"], name="Revenue", marker_color=FOREST)
    fig.add_bar(x=promo["promotion"], y=promo["Gross_Profit"], name="Gross Profit", marker_color=DARK_SAGE)
    fig.add_trace(go.Scatter(x=promo["promotion"], y=promo["Margin"], name="Gross Margin %", yaxis="y2", mode="lines+markers", line=dict(color=GOLD, width=3)))
    fig.update_layout(title="Promotion Revenue, Gross Profit and Margin", barmode="group", yaxis=dict(title="Dollars", tickprefix="$", tickformat=",.0f"), yaxis2=dict(title="Margin %", overlaying="y", side="right", ticksuffix="%"))
    st.plotly_chart(apply_layout(fig, 520), width="stretch")

    c1, c2 = st.columns(2)
    with c1:
        fig = px.bar(promo.sort_values("ROI %"), x="ROI %", y="promotion", orientation="h", title="Promotion ROI %", text_auto=".1f")
        fig.update_traces(marker_color=GOLD)
        fig.update_xaxes(ticksuffix="%")
        st.plotly_chart(apply_layout(fig, 420), width="stretch")
    with c2:
        fig = px.scatter(promo, x="Ad_Spend", y="Net_Profit", size="Revenue", hover_name="promotion", title="Ad Spend vs Net Profit", custom_data=["Revenue"])
        fig.update_traces(marker_color=FOREST, hovertemplate="<b>%{hovertext}</b><br>Ad Spend: $%{x:,.0f}<br>Net Profit: $%{y:,.0f}<br>Revenue: $%{customdata[0]:,.0f}<extra></extra>")
        fig.update_xaxes(tickprefix="$", tickformat=",.0f")
        fig.update_yaxes(tickprefix="$", tickformat=",.0f")
        st.plotly_chart(apply_layout(fig, 420), width="stretch")

    st.subheader("Promotion Scorecard")
    st.dataframe(format_table(promo, ["Revenue", "Gross_Profit", "Net_Profit", "Ad_Spend"], ["Margin", "ROI %"], ["Orders"]), width="stretch", hide_index=True)
