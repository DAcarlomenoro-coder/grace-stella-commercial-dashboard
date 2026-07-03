import streamlit as st


def render(df):
    st.write(f"Rows: {df.shape[0]:,}")
    st.write(f"Columns: {df.shape[1]:,}")
    st.dataframe(df, width="stretch", hide_index=True)
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download Filtered Data", data=csv, file_name="filtered_grace_stella_data.csv", mime="text/csv")
