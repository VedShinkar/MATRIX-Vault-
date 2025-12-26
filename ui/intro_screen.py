import streamlit as st
from ui.common_ui import vault_style

def show_intro(vault):
    vault_style()
    st.markdown("""
    <h1 class="glow">MATRiX</h1>
    <div class="tablet">
    You have not entered a dungeon.<br>
    You have entered a proof.<br><br>
    You are not escaping.<br>
    You are being verified.
    </div>
    """, unsafe_allow_html=True)
    if st.button("Enter Vault"):
        vault.mark_intro_seen()
        st.rerun()
