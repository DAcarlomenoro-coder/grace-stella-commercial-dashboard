import streamlit as st
from config import FOREST, FOREST_DARK, CREAM, BEIGE, GOLD, TEXT, MUTED, DARK_SAGE, CORAL


def inject_css():
    st.markdown(f"""
    <style>
    .stApp {{
        background: {CREAM};
    }}

    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {FOREST} 0%, {FOREST_DARK} 100%);
        border-right: 1px solid rgba(255,255,255,.08);
    }}

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span {{
        color: white !important;
    }}

    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] textarea,
    [data-testid="stSidebar"] div[data-baseweb="select"] > div,
    [data-testid="stSidebar"] div[data-baseweb="input"] > div {{
        background: #FFFFFF !important;
        color: #1F2937 !important;
        border-radius: 12px !important;
        border: 1px solid rgba(255,255,255,.35) !important;
    }}

    [data-testid="stSidebar"] input {{
        color: #1F2937 !important;
        -webkit-text-fill-color: #1F2937 !important;
        caret-color: #1F2937 !important;
    }}

    [data-testid="stSidebar"] div[data-baseweb="select"] span {{
        color: #1F2937 !important;
    }}

    [data-testid="stSidebar"] div[data-baseweb="select"] svg {{
        color: #1F2937 !important;
        fill: #1F2937 !important;
    }}

    .main-title {{
        font-size: 38px;
        font-weight: 900;
        color: {FOREST};
        letter-spacing: -0.5px;
        margin-bottom: 0px;
    }}

    .subtitle {{
        color: {MUTED};
        font-size: 15px;
        margin-bottom: 16px;
    }}

    .page-card {{
        background: white;
        border-radius: 22px;
        padding: 24px;
        border: 1px solid {BEIGE};
        box-shadow: 0px 10px 25px rgba(30,77,58,0.08);
        margin-bottom: 18px;
    }}

    .kpi-card {{
        background: white;
        border-radius: 22px;
        padding: 20px 18px;
        min-height: 160px;
        box-shadow: 0px 8px 22px rgba(30,77,58,0.12);
        border: 1px solid {BEIGE};
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }}

    .kpi-card:hover {{
        transform: translateY(-3px);
        transition: 0.18s ease;
        box-shadow: 0px 12px 28px rgba(30,77,58,0.18);
    }}

    .kpi-icon {{
        font-size: 24px;
        line-height: 1;
    }}

    .kpi-label {{
        font-size: 11px;
        font-weight: 900;
        color: {MUTED};
        letter-spacing: 1px;
        text-transform: uppercase;
    }}

    .kpi-value {{
        font-size: 30px;
        font-weight: 900;
        color: {TEXT};
        white-space: nowrap;
        letter-spacing: -0.5px;
    }}

    .kpi-sub {{
        font-size: 12px;
        color: {DARK_SAGE};
        font-weight: 800;
    }}

    .insight-box {{
        background: white;
        border-left: 6px solid {GOLD};
        border-radius: 18px;
        padding: 24px;
        margin-bottom: 20px;
        color: {TEXT};
        box-shadow: 0px 6px 16px rgba(0,0,0,0.06);
        font-weight: 600;
        line-height: 1.7;
    }}

    .health-card {{
        background: linear-gradient(135deg, #FFFFFF 0%, #F7F6F2 100%);
        border: 1px solid {BEIGE};
        border-radius: 22px;
        padding: 24px;
        box-shadow: 0px 8px 22px rgba(30,77,58,0.10);
        min-height: 260px;
    }}

    .health-score {{
        font-size: 48px;
        font-weight: 900;
        color: {FOREST};
        line-height: 1;
    }}

    .health-label {{
        font-size: 14px;
        font-weight: 900;
        color: {MUTED};
        letter-spacing: 1px;
        text-transform: uppercase;
    }}

    .recommendation-card {{
        background: #FFFFFF;
        border: 1px solid {BEIGE};
        border-radius: 18px;
        padding: 18px;
        box-shadow: 0px 6px 18px rgba(30,77,58,0.08);
        margin-bottom: 12px;
        line-height: 1.55;
    }}

    .footer {{
        text-align: center;
        color: {MUTED};
        font-size: 12px;
        padding: 22px;
        margin-top: 30px;
    }}

    div[data-testid="stDataFrame"] {{
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid {BEIGE};
    }}

    .stDownloadButton button, .stButton button {{
        background: {FOREST} !important;
        color: white !important;
        border-radius: 12px !important;
        border: none !important;
        font-weight: 800 !important;
        padding: 0.6rem 1rem !important;
    }}

    hr {{
        border: none;
        border-top: 1px solid {BEIGE};
        margin: 24px 0;
    }}
    </style>
    """, unsafe_allow_html=True)
