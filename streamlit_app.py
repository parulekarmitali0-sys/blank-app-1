import streamlit as st
#import numpy as np
import PIL as p

st.title("📸 Camera! ")
camera_b=st.checkbox("Enable Camera")
pic=st.camera_input("Take a pic!",disabled= not camera_b,resolution='720p')
if pic:
    st.image(pic,caption="camera working",alt=" My pic!")

st.write(
    "Enjoy the mindless fun! For help and inspiration to build stuff like this, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
