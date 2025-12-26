import streamlit as st
from ui.common_ui import vault_style


def show_concept(*, title, method, why, use):
    """
    Keyword-only concept slide
    """

    vault_style()

    st.markdown(
        f"<h2 class='glow'>{title}</h2>",
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="tablet">
            <p><b>Method Used:</b><br>{method}</p>
            <p><b>Why It Works:</b><br>{why}</p>
            <p><b>Applications:</b><br>{use}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # IMPORTANT: do NOT auto-advance here
    st.info("Read carefully before proceeding.")

