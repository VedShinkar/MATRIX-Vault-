import streamlit as st, base64, os

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def play_sound(p):
    f = os.path.join(BASE, p)
    if not os.path.exists(f): return
    data = base64.b64encode(open(f,"rb").read()).decode()
    st.markdown(f"<audio autoplay><source src='data:audio/mp3;base64,{data}'></audio>",
                unsafe_allow_html=True)
