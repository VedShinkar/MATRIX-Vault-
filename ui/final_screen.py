import streamlit as st
from ui.common_ui import vault_style
from teacher.grading import grade_student
from ui.sound import play_sound


def show_final_screen(vault):
    vault_style()

    play_sound("assets/sounds/correct.mp3")

    st.markdown("""
    <h1 class="glow">THE VAULT ACKNOWLEDGES YOU</h1>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="tablet">
    <p>
    You were never meant to escape.<br><br>

    The Vault was built to recognize understanding —  
    not speed, not memorization, not chance.<br><br>

    You proved structure.<br>
    You found invariance.<br>
    You rebuilt motion.<br>
    You traced change across moving boundaries.<br>
    You decomposed complexity.<br>
    You recognized balance.<br><br>

    <b>The laws are preserved.</b><br>
    <b>The proof is complete.</b><br><br>

    The Vault no longer tests you.<br>
    <b>It obeys you.</b>
    </p>
    </div>
    """, unsafe_allow_html=True)

    score = grade_student(vault.auth.student_id)

    st.success(f"Final Mastery Score: {score}/100")

    if st.button("Generate Certificate"):
        st.session_state.generate_certificate = True
        st.rerun()

    if st.button("Restart Vault"):
        vault.auth.logout()
        st.rerun()
