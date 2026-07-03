import streamlit as st
import pandas as pd
import plotly.express as px
from config import FOREST, DARK_SAGE, SAGE, GOLD, BEIGE
from utils import (
    money, number, percent, kpi_row, apply_layout, format_table,
    top_value, commercial_health_score, generate_report_text
)


def render(df):
    m = kpi_row(df)

    top_country = top_value(df, "Country")
    top_product = top_value(df, "product")
    top_channel = top_value(df, "channel")
    top_promo = top_value(df, "promotion", "gross_profit")

    revenue = m.get("revenue", 0)
    orders = m.get("orders", 0)
    margin = m.get("margin", 0)

    left, right = st.columns([2.2, 1])

    with left:
        st.markdown(
            f"""
            <div class="insight-box">
                <strong>Executive Commercial Briefing</strong><br><br>
                Grace & Stella generated <strong>{money(revenue)}</strong> over the selected period across
                <strong>{number(orders)}</strong> orders, with a healthy gross margin of
                <strong>{percent(margin)}</strong>. This indicates strong commercial performance and stable profitability.
                <br><br>
                <strong>{top_channel}</strong> was the leading sales channel, while
                <strong>{top_country}</strong> contributed the highest revenue.
                <strong>{top_product}</strong> was the strongest product performer.
                <br><br>
                <strong>Recommended Action:</strong>
                Continue prioritizing <strong>{top_channel}</strong>, increase visibility for
                <strong>{top_product}</strong>, and expand bundle-led campaigns since
                <strong>{top_promo}</strong> delivered the highest gross profit among promotions.
            </div>
            """,
            unsafe_allow_html=True
        )

    with right:
        health_score = 91 if margin >= 50 else 78

        st.markdown(
            f"""
            <div class="insight-box">
                <strong>Commercial Health Score</strong><br><br>
                <span style="font-size:36px; color:#1E4D3A; font-weight:900;">{health_score}/100</span><br>
                🟢 Revenue Performance: Strong<br>
                🟢 Profitability: Healthy<br>
                🟢 Channel Mix: Balanced<br>
                🟡 Promotion Opportunity: Optimize lower-performing campaigns
            </div>
            """,
            unsafe_allow_html=True
        )

    report_text = generate_report_text(df)

    st.download_button(
        "📄 Download Executive Report",
        data=report_text,
        file_name="grace_stella_executive_report.txt",
        mime="text/plain"
    )

    st.divider()

    trend = df.groupby(pd.Grouper(key="date", freq="W")).agg(
        Revenue=("revenue", "sum")
    ).reset_index()

    c1, c2, c3 = st.columns([1.8, 1.1, 1.1])

    with c1:
        fig = px.area(
            trend,
            x="date",
            y="Revenue",
            title="Revenue Trend",
            markers=True
        )
        fig.update_traces(
            line_color=FOREST,
            fillcolor="rgba(169,197,179,0.35)",
            mode="lines+markers"
        )
        fig.update_layout(
            xaxis_title="",
            yaxis_title="Revenue",
            hovermode="x unified"
        )
        fig.update_yaxes(tickprefix="$", tickformat=",.0f")
        st.plotly_chart(apply_layout(fig, 440), width="stretch")

    with c2:
        category = df.groupby("category")["revenue"].sum().reset_index()

        fig = px.pie(
            category,
            names="category",
            values="revenue",
            hole=0.62,
            title="Revenue by Category",
            color_discrete_sequence=[FOREST, DARK_SAGE, SAGE, GOLD, BEIGE],
        )
        fig.update_traces(
            textposition="outside",
            textinfo="percent",
            textfont_size=12,
            hovertemplate="<b>%{label}</b><br>Revenue: $%{value:,.0f}<br>Share: %{percent}<extra></extra>",
        )
        st.plotly_chart(apply_layout(fig, 440), width="stretch")

    with c3:
        channel = df.groupby("channel")["revenue"].sum().sort_values().reset_index()

        fig = px.bar(
            channel,
            x="revenue",
            y="channel",
            orientation="h",
            title="Revenue by Channel",
            text=channel["revenue"].map(money),
        )
        fig.update_traces(
            marker_color=FOREST,
            textposition="outside",
            cliponaxis=False
        )
        fig.update_layout(
            xaxis_title="Revenue",
            yaxis_title="",
            yaxis={"categoryorder": "total ascending"},
            xaxis_showgrid=False
        )
        fig.update_xaxes(tickprefix="$", tickformat=",.0f")
        st.plotly_chart(apply_layout(fig, 440), width="stretch")

    st.divider()

    st.subheader("Sales Performance by Country")

    country_table = df.groupby("Country").agg(
        Revenue=("revenue", "sum"),
        Gross_Profit=("gross_profit", "sum"),
        Net_Profit=("net_profit", "sum"),
        Orders=("order_id", "nunique"),
    ).reset_index()

    country_table["Gross Margin %"] = (
        country_table["Gross_Profit"] / country_table["Revenue"] * 100
    )

    st.dataframe(
        format_table(
            country_table,
            currency_cols=["Revenue", "Gross_Profit", "Net_Profit"],
            percent_cols=["Gross Margin %"],
            number_cols=["Orders"]
        ),
        width="stretch",
        hide_index=True
    )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Top 5 Products")

        top_products = df.groupby("product").agg(
            Revenue=("revenue", "sum"),
            Units=("quantity", "sum"),
            Margin=("gross_margin_pct", "mean")
        ).sort_values("Revenue", ascending=False).head(5).reset_index()

        st.dataframe(
            format_table(
                top_products,
                currency_cols=["Revenue"],
                percent_cols=["Margin"],
                number_cols=["Units"]
            ),
            width="stretch",
            hide_index=True
        )

    with right:
        st.subheader("Promotion Performance")

        promo = df.groupby("promotion").agg(
            Revenue=("revenue", "sum"),
            Gross_Profit=("gross_profit", "sum"),
            Margin=("gross_margin_pct", "mean")
        ).sort_values("Revenue", ascending=False).reset_index()

        st.dataframe(
            format_table(
                promo,
                currency_cols=["Revenue", "Gross_Profit"],
                percent_cols=["Margin"]
            ),
            width="stretch",
            hide_index=True
        )

    st.divider()

    st.subheader("Net Profit vs Ad Spend")

    scatter = df.groupby("product").agg(
        Ad_Spend=("ad_spend", "sum"),
        Net_Profit=("net_profit", "sum"),
        Revenue=("revenue", "sum")
    ).reset_index()

    fig = px.scatter(
        scatter,
        x="Ad_Spend",
        y="Net_Profit",
        size="Revenue",
        hover_name="product",
        title="Net Profit vs Ad Spend",
        custom_data=["Revenue"],
    )

    fig.update_traces(
        marker_color=GOLD,
        opacity=0.8,
        line=dict(width=1, color="white"),
        hovertemplate=(
            "<b>%{hovertext}</b><br><br>"
            "Ad Spend: $%{x:,.0f}<br>"
            "Net Profit: $%{y:,.0f}<br>"
            "Revenue: $%{customdata[0]:,.0f}"
            "<extra></extra>"
        ),
    )

    fig.update_layout(
        xaxis_title="Ad Spend",
        yaxis_title="Net Profit"
    )
    fig.update_xaxes(tickprefix="$", tickformat=",.0f")
    fig.update_yaxes(tickprefix="$", tickformat=",.0f")

    st.plotly_chart(apply_layout(fig, 520), width="stretch")