
# pages/Poster.py
import streamlit as st
import time

st.set_page_config(page_title="Poster · Multimedia Container", page_icon="🖼️", layout="wide")
st.title('Poster')
st.image("assets/version1/luna_park_poster.png")


st.title("Banner")
tab1, tab2 = st.tabs(["New (Horror themed)", "Old"])
with tab1:
    st.image("assets/version2/luna_park_banner.png", width='stretch')
with tab2:
    st.image("assets/version1/luna_park_banner.png", width='stretch')

