import streamlit as st
from PIL import Image

from engine.vault_state import VaultState
from teacher.dashboard import teacher_dashboard

# Levels
from levels.level1_rank import run_level1
from levels.level2_eigen import run_level2
from levels.level3_taylor import run_level3
from levels.level4_motion import run_level4
from levels.level5_leibniz import run_level5
from levels.level6_partial import run_level6
from levels.level7_exact import run_level7

from teacher.assignment_map import get_student_assignment
from teacher.assignments import load_assignments
from teacher.analytics import load_student_logs
from ui.certificate_ui import certificate_screen

# ------------------------------
# PAGE CONFIG
# ------------------------------
st.set_page_config(
    page_title="MATRiX Vault",
    layout="wide"
)

# ------------------------------
# INIT VAULT
# ------------------------------
vault = VaultState()


# ------------------------------
# OPENING SCENE (ONLY ONCE)
# ------------------------------
if not vault.opening_seen:

    col1, col2 = st.columns([1, 6])

    with col1:
        logo = Image.open("assets/images/pccoe_logo.jpg")
        st.image(logo, width=120)

    with col2:
        st.markdown("## Pimpri Chinchwad College Of Engineering (PCCOE)")
        st.markdown("### Learning Algebra Using Conceptualization (LAUC)")
        st.markdown("**Course Instructor:** Prof. Sujata Bhamre")
        st.markdown("**Team NAMES:** VED SHINKAR, RUGVED CHOUDHARI, ATHARV KAKADE")
        st.markdown("**Team PRN:** 125B1E221, 125B1E237, 125B1E230")

    st.divider()

    st.markdown(
        """
        *Long before computation, there was structure.*

        *This Vault does not reward speed.*  
        *It rewards understanding.*

        **Proceed only if you seek truth, not shortcuts.**
        """
    )

    if st.button("Enter the Vault"):
        vault.mark_opening_seen()
        st.rerun()

    st.stop()

# ------------------------------
# LOGIN
# ------------------------------
if not vault.auth.logged_in:
    st.subheader("Student Login")

    student_id = st.text_input("Student ID (PRN)")
    role = st.radio("Role", ["Student", "Teacher"])

    if st.button("Enter"):
        vault.auth.login(student_id, role)
        st.rerun()

    st.stop()

# ------------------------------
# TEACHER DASHBOARD
# ------------------------------
if st.session_state.role == "Teacher":
    teacher_dashboard()
    st.stop()

# ------------------------------
# ASSIGNMENT ENFORCEMENT
# ------------------------------
assignment_index = get_student_assignment(vault.auth.student_id)

if assignment_index is not None:
    assignment = load_assignments()[assignment_index]
    vault.allowed_levels = assignment["levels"]

    if assignment.get("exam_mode"):
        vault.enable_exam_mode()
else:
    vault.allowed_levels = [
        "level1", "level2", "level3",
        "level4", "level5", "level6", "level7"
    ]

# ------------------------------
# FINAL COMPLETION CHECK
# ------------------------------
if vault.current_level > 7:
    logs = load_student_logs()
    certificate_screen(vault, logs)
    st.stop()

# ------------------------------
# LEVEL ROUTER
# ------------------------------
LEVEL_ROUTER = {
    1: run_level1,
    2: run_level2,
    3: run_level3,
    4: run_level4,
    5: run_level5,
    6: run_level6,
    7: run_level7
}

current_level_id = f"level{vault.current_level}"

if current_level_id not in vault.allowed_levels:
    st.warning("This level is locked by your assignment.")
    st.stop()

# ------------------------------
# RUN CURRENT LEVEL
# ------------------------------
LEVEL_ROUTER[vault.current_level](vault)
