import streamlit as st
import pandas as pd

PAGES = [
    "🏠 Executive Overview",
    "📈 Sales Analysis",
    "📦 Product Analysis",
    "🎯 Promotion Analysis",
    "🌍 Geographic Analysis",
    "💰 Profitability",
    "🤖 AI Insights",
    "🗂 Data Explorer",
]


def _all_select(label, values, key):
    values = sorted([str(v) for v in values if pd.notna(v)])
    return st.sidebar.selectbox(label, ["All"] + values, key=key)


def render_sidebar(df):
    st.sidebar.markdown("""
    <h1 style='font-size:42px; line-height:0.9; margin-bottom:4px;'>grace<br>& stella</h1>
    <p style='font-size:13px; letter-spacing:2px; margin-top:0;'>COMMERCIAL INTELLIGENCE</p>
    <hr>
    """, unsafe_allow_html=True)

    page = st.sidebar.radio("Navigation", PAGES)
    page = page.split(" ", 1)[1]

    st.sidebar.markdown("## Filters")

    date_range = st.sidebar.date_input(
        "Date Range",
        value=(df["date"].min().date(), df["date"].max().date()),
        min_value=df["date"].min().date(),
        max_value=df["date"].max().date(),
    )

    country = _all_select("Country", df["Country"].dropna().unique(), "country_filter")
    state = _all_select("Region / State", df["Region/State"].dropna().unique(), "state_filter")
    category = _all_select("Category", df["category"].dropna().unique(), "category_filter")
    channel = _all_select("Channel", df["channel"].dropna().unique(), "channel_filter")
    promotion = _all_select("Promotion", df["promotion"].dropna().unique(), "promotion_filter")

    filtered = df.copy()
    if len(date_range) == 2:
        start_date = pd.to_datetime(date_range[0])
        end_date = pd.to_datetime(date_range[1])
        filtered = filtered[(filtered["date"] >= start_date) & (filtered["date"] <= end_date)]

    if country != "All": filtered = filtered[filtered["Country"].astype(str) == country]
    if state != "All": filtered = filtered[filtered["Region/State"].astype(str) == state]
    if category != "All": filtered = filtered[filtered["category"].astype(str) == category]
    if channel != "All": filtered = filtered[filtered["channel"].astype(str) == channel]
    if promotion != "All": filtered = filtered[filtered["promotion"].astype(str) == promotion]

    st.sidebar.markdown("---")
    st.sidebar.caption(f"Filtered rows: {len(filtered):,}")
    return page, filtered
