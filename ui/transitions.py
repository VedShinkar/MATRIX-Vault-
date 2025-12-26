import streamlit as st
import time

def fade_in(text, delay=0.8):
    st.markdown(
        f"""
        <div class="fade-in" style="text-align:center;">
            {text}
        </div>
        """,
        unsafe_allow_html=True
    )
    time.sleep(delay)


def cinematic_transition(message="Vault transitioning...", delay=1.5):
    st.markdown(
        f"""
        <div class="fade-out" style="text-align:center; font-size:22px;">
            {message}
        </div>
        """,
        unsafe_allow_html=True
    )
    time.sleep(delay)
    st.rerun()
