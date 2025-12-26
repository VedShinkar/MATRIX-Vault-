import streamlit as st
import sympy as sp

from engine.difficulty import generate_problem
from ui.sound import play_sound
from ui.concept_slide import show_concept
from teacher.analytics import save_student_log


def run_level2(vault):
    LEVEL = "level2"
    difficulty = "medium" if vault.exam_mode else st.radio(
        "Difficulty", ["easy", "medium", "hard"]
    )

    vault.memory.start(LEVEL, difficulty, vault.exam_mode)
    prob = generate_problem(LEVEL, difficulty)
    M = sp.Matrix(prob["matrix"])

    # ---------------- CHALLENGE ----------------
    if vault.level_phase == "challenge":
        st.latex(M)
        user = st.number_input("Enter any eigenvalue")

        if st.button("Submit"):
            vault.memory.attempt(LEVEL, difficulty)

            if round(user, 3) in prob["eigenvalues"]:
                play_sound("assets/sounds/correct.mp3")
                vault.memory.finish(LEVEL, difficulty)
                save_student_log(vault.auth.student_id, vault.memory.logs)

                vault.show_explanation()
                st.rerun()
            else:
                play_sound("assets/sounds/wrong.mp3")
                st.error("Incorrect eigenvalue.")

    # ---------------- EXPLANATION ----------------
    else:
        show_concept(
            title="Eigenvalues",
            method="det(A − λI) = 0",
            why="Eigenvalues represent invariant scaling directions.",
            use="Stability, vibrations, PCA"
        )

        if st.button("Proceed to Level 3 ▶"):
            vault.advance()
            st.rerun()
