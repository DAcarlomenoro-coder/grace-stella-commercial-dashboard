from datetime import datetime
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from config import FOREST, DARK_SAGE, SAGE, GOLD, BEIGE, TEXT, MUTED


def money(x):
    x = 0 if pd.isna(x) else float(x)
    if abs(x) >= 1_000_000:
        return f"${x/1_000_000:.2f}M"
    if abs(x) >= 1_000:
        return f"${x/1_000:.0f}K"
    return f"${x:,.0f}"


def money_full(x):
    x = 0 if pd.isna(x) else float(x)
    return f"${x:,.0f}"


def number(x):
    x = 0 if pd.isna(x) else float(x)
    if abs(x) >= 1_000_000:
        return f"{x/1_000_000:.2f}M"
    if abs(x) >= 1_000:
        return f"{x/1_000:.1f}K"
    return f"{x:,.0f}"


def percent(x):
    x = 0 if pd.isna(x) else float(x)
    return f"{x:.1f}%"


def raw_metrics(df):
    revenue = df["revenue"].sum()
    gp = df["gross_profit"].sum()
    net = df["net_profit"].sum()
    orders = df["order_id"].nunique()
    customers = df["customer_id"].nunique()
    units = df["quantity"].sum()
    aov = revenue / orders if orders else 0
    margin = gp / revenue * 100 if revenue else 0
    ad_spend = df["ad_spend"].sum()
    return {
        "revenue": revenue,
        "gross_profit": gp,
        "net_profit": net,
        "orders": orders,
        "customers": customers,
        "units": units,
        "aov": aov,
        "margin": margin,
        "ad_spend": ad_spend,
    }


def kpi_card(label, value, subtext, icon):
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon">{icon}</div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-sub">{subtext}</div>
    </div>
    """, unsafe_allow_html=True)


def kpi_row(df):
    m = raw_metrics(df)
    cols = st.columns(6)
    with cols[0]: kpi_card("Revenue", money(m["revenue"]), "Filtered sales", "💰")
    with cols[1]: kpi_card("Gross Profit", money(m["gross_profit"]), "Revenue less COGS", "📈")
    with cols[2]: kpi_card("Net Profit", money(m["net_profit"]), "After costs & fees", "💵")
    with cols[3]: kpi_card("Orders", number(m["orders"]), "Unique orders", "🛒")
    with cols[4]: kpi_card("Customers", number(m["customers"]), "Unique customers", "👥")
    with cols[5]: kpi_card("AOV", money(m["aov"]), "Average order value", "🏷️")
    return m


def page_header(title, subtitle="Executive commercial performance review"):
    left, right = st.columns([4, 1])
    with left:
        st.markdown(f"""
        <div class='main-title'>{title}</div>
        <div class='subtitle'>{subtitle}</div>
        """, unsafe_allow_html=True)
    with right:
        st.metric("Last Refresh", datetime.now().strftime("%b %d"), datetime.now().strftime("%I:%M %p"))


def apply_layout(fig, height=430):
    fig.update_layout(
        height=height,
        template="simple_white",
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(family="Arial", size=12, color=TEXT),
        title_font=dict(size=18, color=FOREST),
        margin=dict(l=60, r=50, t=70, b=60),
        hoverlabel=dict(bgcolor="white", font_size=12, font_color=TEXT),
        legend=dict(font=dict(size=11), bgcolor="rgba(255,255,255,0)"),
    )
    return fig


def format_table(df, currency_cols=None, percent_cols=None, number_cols=None):
    out = df.copy()
    currency_cols = currency_cols or []
    percent_cols = percent_cols or []
    number_cols = number_cols or []
    for col in currency_cols:
        if col in out.columns:
            out[col] = out[col].map(money_full)
    for col in percent_cols:
        if col in out.columns:
            out[col] = out[col].map(percent)
    for col in number_cols:
        if col in out.columns:
            out[col] = out[col].map(lambda x: f"{float(x):,.0f}" if not pd.isna(x) else "0")
    return out


def safe_idxmax(series):
    if series.empty or series.sum() == 0:
        return "N/A"
    return series.idxmax()


def top_value(df, group_col, metric_col="revenue"):
    grouped = df.groupby(group_col)[metric_col].sum()
    return safe_idxmax(grouped)


def commercial_health_score(df):
    m = raw_metrics(df)
    score = 0
    score += min(m["margin"] / 60 * 30, 30)
    score += 25 if m["net_profit"] > 0 else 5
    score += min((m["revenue"] / max(df["revenue"].sum(), 1)) * 20, 20)
    score += 15 if m["orders"] > 0 else 0
    score += 10 if m["ad_spend"] == 0 or (m["net_profit"] / m["ad_spend"] if m["ad_spend"] else 1) > 1 else 5
    return round(min(score, 100))


def generate_report_text(df):
    m = raw_metrics(df)
    top_country = top_value(df, "Country")
    top_product = top_value(df, "product")
    top_channel = top_value(df, "channel")
    top_promo = top_value(df, "promotion", "gross_profit")
    return f"""Grace & Stella — 90-Day Commercial Performance Review

Revenue reached {money_full(m['revenue'])} across {number(m['orders'])} orders, with gross margin at {percent(m['margin'])}. {top_channel} was the strongest sales channel, {top_country} was the leading revenue market, and {top_product} led product performance.

Commercial recommendation: continue prioritizing {top_channel}, monitor margin impact from discounting, and expand bundle-led campaigns because {top_promo} delivered the highest gross profit among promotions.

Built by Carlo Menoro | Python • Streamlit • Plotly • Excel
Generated: {datetime.now().strftime('%b %d, %Y %I:%M %p')}"""
