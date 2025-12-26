import streamlit as st, time

def start_timer(sec):
    if "timer" not in st.session_state:
        st.session_state.timer = time.time()
    left = sec - int(time.time() - st.session_state.timer)
    st.write(f"⏳ Time Left: {max(0,left)}s")
    if left <= 0:
        st.error("Time Over")
        st.stop()
