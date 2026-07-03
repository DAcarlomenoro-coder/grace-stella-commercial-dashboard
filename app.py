import streamlit as st
from data_loader import load_data
from filters import render_sidebar
from styles import inject_css
from utils import page_header
from views import overview, sales, products, promotion, geography, profit, insights, explorer

st.set_page_config(
    page_title="Grace & Stella Commercial Intelligence",
    page_icon="🌿",
    layout="wide"
)

inject_css()

df = load_data()
page, filtered = render_sidebar(df)

page_header("Grace & Stella", "Commercial Intelligence Platform • 90-Day Executive Performance Review")

if filtered.empty:
    st.warning("No data available for the selected filters. Please adjust the sidebar filters.")
    st.stop()

if page == "Executive Overview":
    overview.render(filtered)
elif page == "Sales Analysis":
    sales.render(filtered)
elif page == "Product Analysis":
    products.render(filtered)
elif page == "Promotion Analysis":
    promotion.render(filtered)
elif page == "Geographic Analysis":
    geography.render(filtered)
elif page == "Profitability":
    profit.render(filtered)
elif page == "AI Insights":
    insights.render(filtered)
elif page == "Data Explorer":
    explorer.render(filtered)

st.markdown("""
<div class="footer">
    Grace & Stella Commercial Intelligence Dashboard<br>
    Built by Carlo Menoro • Python • Streamlit • Plotly • Excel
</div>
""", unsafe_allow_html=True)
