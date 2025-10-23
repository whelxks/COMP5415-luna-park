
# app.py
# -*- coding: utf-8 -*-
#Create an entry point script that defines and connects your pages
import streamlit as st
st.set_page_config(
    page_title="A1", #title on  the tab
    page_icon="🎬", 
    layout="wide")

st.markdown(
    """
    <style>
    .stAppToolbar {
        box-shadow: 0 2px 6px rgba(0,0,0,0.3);
        padding-top: 50px;
        height: fit-content;
        background-color: white;
    }

    .stLogo {
        height: 6rem;
        margin: 0rem 2rem 0.4rem 0.8rem;
        object-fit: contain;
        max-width: 96px;

    }
    
    .stIconEmoji {
        font-size: 0.8rem;
    }

    .stTopNavLink {
        gap: 0.2rem;
    }

    [data-testid="stSidebar"][aria-expanded="true"] > div > div > div > img {
        margin: 0rem;
    }   


    .stMainBlockContainer.block-container {
        padding-right: 2rem;
        padding-left: 2rem;
        padding-bottom: 3rem;
    }
 
    .app-footer {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: #ffffff;
        color: black;
        text-align: center;
        padding: 10px;
        font-size: 14px;
        box-shadow: 0 -2px 6px rgba(0,0,0,0.3);
        z-index: 1000;
    }
    </style>

    <div class="app-footer">
     ❤️ Join us for halloween at luna park ❤️
    </div>
    """,
    unsafe_allow_html=True
)

st.logo('assets/version1/luna_park_logo.png', size="large", link=None, icon_image=None)

about_page = st.Page("pages/About.py", title="About", icon="❓")
poster_page = st.Page("pages/Poster.py", title="Poster / Banner", icon="🖼️")
video_chapter_page = st.Page("pages/Chapter.py", title="Video Chapter", icon="🎬")
story_page = st.Page("pages/Story.py", title="Storyboard", icon="📕")
models_page = st.Page("pages/Model.py", title="Models", icon="🗿")

pg = st.navigation([about_page, poster_page,story_page, models_page, video_chapter_page],position="top")
pg.run()







