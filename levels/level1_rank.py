import streamlit as st
import sympy as sp

from engine.difficulty import generate_problem
from engine.explanations import level1_rank_explanation
from ui.timer import start_timer
from ui.sound import play_sound
from ui.concept_slide import show_concept
from teacher.analytics import save_student_log


def run_level1(vault):
    LEVEL = "level1"

    # =============================
    # PHASE 1 — CHALLENGE
    # =============================
    if vault.level_phase == "challenge":

        difficulty = "medium" if vault.exam_mode else st.radio(
            "Difficulty", ["easy", "medium", "hard"], key="lvl1_diff"
        )

        vault.memory.start(LEVEL, difficulty, vault.exam_mode)

        if vault.exam_mode:
            start_timer(120)

        prob = generate_problem(LEVEL, difficulty)
        M = sp.Matrix(prob["matrix"])

        st.markdown("### Given Matrix")
        st.latex(M)

        user = st.number_input(
            "Enter Rank",
            min_value=0,
            max_value=M.rows,
            key="lvl1_rank_input"
        )

        if st.button("Submit", key="lvl1_submit"):
            vault.memory.attempt(LEVEL, difficulty)

            if user == prob["answer"]:
                play_sound("assets/sounds/correct.mp3")
                vault.memory.finish(LEVEL, difficulty)

                # ✅ DO NOT ADVANCE HERE
                vault.show_explanation()
                save_student_log(vault.auth.student_id, vault.memory.logs)

                st.rerun()

            else:
                play_sound("assets/sounds/wrong.mp3")
                st.error("Incorrect rank.")
                st.info(level1_rank_explanation())

    # =============================
    # PHASE 2 — EXPLANATION
    # =============================
    elif vault.level_phase == "explain":

        show_concept(
            title="Rank of a Matrix",
            method="Row Reduction (Echelon / RREF)",
            why=(
                "The rank of a matrix is the number of linearly independent rows. "
                "Row operations preserve linear independence, which is why "
                "echelon or reduced row echelon form is used to compute rank."
            ),
            use="Structural analysis, network solvability"
        )

        if st.button("Proceed to Level 2 ▶", key="lvl1_continue"):
            vault.advance()
            st.rerun()
