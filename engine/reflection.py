import streamlit as st
from ui.common_ui import vault_style

def show_reflection(title, points):
    vault_style()
    st.markdown(f"### {title}")

    st.markdown("<div class='tablet'>", unsafe_allow_html=True)
    for p in points:
        st.markdown(f"- {p}")
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("Continue"):
        st.rerun()
