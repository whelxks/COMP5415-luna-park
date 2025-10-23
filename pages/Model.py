import streamlit as st


tab1, tab2 = st.tabs(["New", "Old"])
with tab1:
    row1 = st.columns(3)
    row2 = st.columns(3)

    # List of your images
    images = [
    "assets/version2/models/entrance_lighted.png",
    ]

    # Show different image in each column
    for col, image_path in zip(row1 + row2, images):
        with col:
            st.image(image_path)


with tab2:
    row1 = st.columns(3)
    row2 = st.columns(3)

    # List of your images
    images = [
    "assets/version1/models/luna_bumper.png",
    "assets/version1/models/luna_entrance.png",
    "assets/version1/models/luna_ferris.png",
    "assets/version1/models/luna_sg_doll.png",
    "assets/version1/models/luna_zayne_front.png",
    "assets/version1/models/luna_zayne_side.png",
    ]

    # Show different image in each column
    for col, image_path in zip(row1 + row2, images):
        with col:
            st.image(image_path)

