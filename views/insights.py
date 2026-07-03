import streamlit as st
from utils import raw_metrics, money, number, percent, top_value, generate_report_text


def render(df):
    m = raw_metrics(df)
    top_country = top_value(df, "Country")
    top_state = top_value(df, "Region/State")
    top_product = top_value(df, "product")
    top_channel = top_value(df, "channel")
    top_promo = top_value(df, "promotion", "gross_profit")
    top_category = top_value(df, "category")

    insights = [
        ("Commercial Performance", f"Revenue reached {money(m['revenue'])} across {number(m['orders'])} orders while maintaining {percent(m['margin'])} gross margin."),
        ("Channel Priority", f"{top_channel} is the strongest revenue channel and should remain a priority for promotion planning and inventory allocation."),
        ("Market Opportunity", f"{top_country} is the leading revenue market, while {top_state} is the strongest state or region within the current filters."),
        ("Product Focus", f"{top_product} is the top-performing product by revenue. Consider using it as a hero product in bundles and campaigns."),
        ("Promotion Strategy", f"{top_promo} generated the highest gross profit among promotions. Continue testing bundle-led campaigns while monitoring ROI."),
        ("Category Strategy", f"{top_category} leads category performance. Evaluate assortment depth and margin contribution within this category."),
    ]

    for title, body in insights:
        st.markdown(f"""
        <div class="recommendation-card">
            <strong>{title}</strong><br>
            {body}
        </div>
        """, unsafe_allow_html=True)

    report = generate_report_text(df)
    st.download_button("📄 Download Executive Report", data=report, file_name="grace_stella_executive_report.txt", mime="text/plain")
