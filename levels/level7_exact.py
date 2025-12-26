import streamlit as st
from engine.difficulty import generate_problem
from ui.sound import play_sound
from ui.concept_slide import show_concept
from teacher.analytics import save_student_log


def run_level7(vault):
    LEVEL = "level7"
    difficulty = "medium" if vault.exam_mode else st.radio(
        "Difficulty", ["easy", "medium", "hard"]
    )

    vault.memory.start(LEVEL, difficulty, vault.exam_mode)
    prob = generate_problem(LEVEL, difficulty)

    if vault.level_phase == "challenge":
        st.markdown(f"**M(x,y) = {prob['M']}**")
        st.markdown(f"**N(x,y) = {prob['N']}**")

        choice = st.radio("Is the equation exact?", ["Yes", "No"])
        correct = "Yes" if prob["exact"] else "No"

        if st.button("Submit"):
            vault.memory.attempt(LEVEL, difficulty)

            if choice == correct:
                play_sound("assets/sounds/correct.mp3")
                vault.memory.finish(LEVEL, difficulty)
                save_student_log(vault.auth.student_id, vault.memory.logs)

                vault.show_explanation()
                st.rerun()
            else:
                play_sound("assets/sounds/wrong.mp3")
                st.error("Incorrect classification.")

    else:
        show_concept(
            title="Exact Differential Equations",
            method="∂M/∂y = ∂N/∂x",
            why="Path-independent energy systems.",
            use="Thermodynamics, conservation laws"
        )

        if st.button("Complete the Vault ▶"):
            vault.advance()
            st.rerun()
