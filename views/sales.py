import streamlit as st
import pandas as pd
import plotly.express as px
from config import FOREST, GOLD, DARK_SAGE
from utils import apply_layout, format_table


def render(df):
    daily = df.groupby("date").agg(
        Revenue=("revenue", "sum"), Orders=("order_id", "nunique"), Units=("quantity", "sum")
    ).reset_index()

    fig = px.line(daily, x="date", y="Revenue", title="Daily Revenue", markers=True)
    fig.update_traces(line_color=FOREST)
    fig.update_yaxes(tickprefix="$", tickformat=",.0f")
    st.plotly_chart(apply_layout(fig, 430), width="stretch")

    c1, c2 = st.columns(2)
    with c1:
        channel = df.groupby("channel").agg(Revenue=("revenue", "sum"), Orders=("order_id", "nunique")).reset_index()
        fig = px.bar(channel, x="channel", y="Revenue", title="Revenue by Channel", text_auto=".2s")
        fig.update_traces(marker_color=FOREST)
        fig.update_yaxes(tickprefix="$", tickformat=",.0f")
        st.plotly_chart(apply_layout(fig, 410), width="stretch")
    with c2:
        country = df.groupby("Country").agg(Revenue=("revenue", "sum"), Orders=("order_id", "nunique")).reset_index()
        fig = px.bar(country, x="Country", y="Revenue", title="Revenue by Country", text_auto=".2s")
        fig.update_traces(marker_color=DARK_SAGE)
        fig.update_yaxes(tickprefix="$", tickformat=",.0f")
        st.plotly_chart(apply_layout(fig, 410), width="stretch")

    st.subheader("Sales Detail")
    summary = df.groupby(["channel", "Country"]).agg(
        Revenue=("revenue", "sum"), Orders=("order_id", "nunique"), Units=("quantity", "sum")
    ).reset_index()
    st.dataframe(format_table(summary, ["Revenue"], [], ["Orders", "Units"]), width="stretch", hide_index=True)
