import streamlit as st
VIDEO_URL = "assets/version2/combined_compressed.mp4" 

# Define your chapters (label -> start time in seconds)
CHAPTERS = {
    "Intro": 0,
    "Scene 1": 15,
    "Scene 2": 37,
    "Scene 3": 53,
}

st.title("Video Chapters")

url = "https://drive.google.com/file/d/1LJZt1VrMfdBZ0DEoIQexuLUzjAnTKWxS/view?usp=sharing"
st.write("if not able to load, head to [link](%s)" % url)

# Keep current chapter time in session state
st.session_state.setdefault("chapter_time", 0)

# Main player (jumps to selected chapter)
with st.container(width=800):
    cols = st.columns(len(CHAPTERS),gap='medium')
    for i, (label, t) in enumerate(CHAPTERS.items()):
        with cols[i]:
            if st.button(label):
                st.session_state["chapter_time"] = t
    st.video(VIDEO_URL, start_time=st.session_state["chapter_time"])
    st.caption(f"Current chapter start: {st.session_state['chapter_time']}s")