import streamlit as st
from ui.common_ui import vault_style

def show_opening_scene(vault):
    vault_style()

    # -------------------------
    # Title
    # -------------------------
    st.markdown("""
    <div style="text-align:center; margin-top:30px;">
        <h1 class="glow">MATRiX</h1>
        <h3>Learning Algebra Using Conceptualization (LAUC)</h3>
    </div>
    """, unsafe_allow_html=True)

    # -------------------------
    # College Logo
    # -------------------------
    st.markdown("<div style='text-align:center; margin-top:25px;'>",
                unsafe_allow_html=True)

    st.image(
        "assets/images/pccoe_logo.jpg",
        width=220
    )

    st.markdown("</div>", unsafe_allow_html=True)

    # -------------------------
    # Academic Details (FIXED)
    # -------------------------
    st.markdown("""
    <div class="tablet" style="text-align:center; font-size:17px; line-height:1.6;">
        <b>Pimpri Chinchwad College Of Engineering</b><br>
        <span style="font-size:14px;">(PCCOE)</span><br><br>

        <b>Subject</b><br>
        Learning Algebra Using Conceptualization (LAUC)<br><br>

        <b>Course Instructor</b><br>
        Prof. Sujata Bhamre<br><br>

        <b>Project Team</b><br>
        PRN – 125B1E221 [VED SHINKAR]<br>
        PRN – 125B1E237 [RUGVED CHOUDHARI]<br>
        PRN – 125B1E230 [ATHARV KAKADE]
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------
    # Continue Button
    # -------------------------
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Enter the Vault"):
            vault.mark_opening_seen()
            st.rerun()
