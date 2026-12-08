from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Klaster Sarana Kesehatan", layout="wide")

# Hilangkan padding bawaan Streamlit supaya tampilan penuh (nyaman di HP)
st.markdown(
    """
    <style>
    .block-container {padding: 0.5rem 0.5rem 0 0.5rem; max-width: 100%;}
    header, footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = next(Path(__file__).parent.glob("*.html"))  # pakai file .html apa pun namanya
html = html_path.read_text(encoding="utf-8")

components.html(html, height=1200, scrolling=True)
