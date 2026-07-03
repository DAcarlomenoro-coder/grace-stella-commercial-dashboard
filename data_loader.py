import pandas as pd
import streamlit as st

FILE_PATH = "data/Grace_Stella_90Day_Commercial_Dashboard.xlsx"

@st.cache_data
def load_data():
    df = pd.read_excel(FILE_PATH, sheet_name="Data")
    df.columns = df.columns.str.strip()
    df["date"] = pd.to_datetime(df["date"])
    return df
