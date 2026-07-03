import streamlit as st
import plotly.express as px
from config import FOREST, SAGE, BEIGE
from utils import apply_layout, format_table


def render(df):
    country = df.groupby("Country").agg(
        Revenue=("revenue", "sum"), Gross_Profit=("gross_profit", "sum"), Orders=("order_id", "nunique")
    ).reset_index()
    country["Gross Margin %"] = country["Gross_Profit"] / country["Revenue"] * 100

    fig = px.choropleth(
        country, locations="Country", locationmode="country names", color="Revenue", hover_name="Country",
        hover_data={"Revenue": ":,.0f", "Gross_Profit": ":,.0f", "Orders": ":,.0f", "Gross Margin %": ":.1f"},
        color_continuous_scale=[[0, BEIGE], [0.5, SAGE], [1, FOREST]], title="Revenue by Country"
    )
    st.plotly_chart(apply_layout(fig, 520), width="stretch")

    state = df.groupby("Region/State").agg(Revenue=("revenue", "sum"), Orders=("order_id", "nunique")).sort_values("Revenue", ascending=False).head(15).reset_index()
    fig = px.bar(state.sort_values("Revenue"), x="Revenue", y="Region/State", orientation="h", title="Top States / Regions by Revenue", text_auto=".2s")
    fig.update_traces(marker_color=FOREST)
    fig.update_xaxes(tickprefix="$", tickformat=",.0f")
    st.plotly_chart(apply_layout(fig, 500), width="stretch")

    st.subheader("Country Scorecard")
    st.dataframe(format_table(country, ["Revenue", "Gross_Profit"], ["Gross Margin %"], ["Orders"]), width="stretch", hide_index=True)
