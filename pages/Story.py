
# pages/Poster.py
import streamlit as st
import time

st.set_page_config(page_title="Poster · Multimedia Container", page_icon="🖼️", layout="wide")
st.title('Storyboard')

tab1, tab2 = st.tabs(["New", "Old"])
with tab1:
    row1 = st.columns(2)
    row2 = st.columns(2)
    image_data = [
        {"path": "assets/version2/storyboard/1.png", "caption": "The character waves against the night background of Luna Park, welcoming her viewers (filming in selfie mode). Cheerful music in the background.", "title": "Vlog intro"},
        {"path": "assets/version2/storyboard/2.png", "caption": "The character enters Luna Park as fog rolls through the entrance, accompanied by eerie Halloween music that creates an unsettling atmosphere.", "title": "Luna park face"}, 
        {"path": "assets/version2/storyboard/3.png", "caption": "As the Ferris wheel rotates, the camera glides across to a cabin where the character sits, gesturing toward something in the distance.", "title": "Luna park sky ride"},
        {"path": "assets/version2/storyboard/4.png", "caption": "The character stands beside the squid game doll, as the countdown timer goes down to  0 in the background.", "title": "Squid Game Experience"}
    ]

    for col, img_info in zip(row1 + row2, image_data):
        with col:
            st.subheader(img_info["title"])
            st.image(img_info["path"], caption=img_info["caption"])

with tab2:
    row1 = st.columns(2)
    row2 = st.columns(2)
    image_data = [
        {"path": "assets/version1/storyboard/storyboard_1.jpg", "caption": "The character arrives at Luna Park on a bright, sunny day. Upbeat carnival music is playing in the background.", "title": "Entrance"},
        {"path": "assets/version1/storyboard/storyboard_2.jpg", "caption": "As the Ferris wheel rotates, the camera zooms into the character sitting inside a carriage, panning into Sydney Harbour Bridge. Gentle water lapping sounds blend with the ambient audio.", "title": "Ferris Wheel"}, 
        {"path": "assets/version1/storyboard/storyboard_3.jpg", "caption": "The character enjoys a bumper car ride, colliding playfully with other vehicles. Crash sound effects when collision occurs.", "title": "Bumper Car"},
        {"path": "assets/version1/storyboard/storyboard_4.jpg", "caption": "The character stands beside the squid game doll and pink guard, as the countdown timer goes down to  0 in the background. Suspense music plays in the background.", "title": "Squid Game Experience"}
    ]

    for col, img_info in zip(row1 + row2, image_data):
        with col:
            st.subheader(img_info["title"])
            st.image(img_info["path"], caption=img_info["caption"])



