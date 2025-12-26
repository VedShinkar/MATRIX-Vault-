import streamlit as st
from engine.difficulty import generate_problem
from ui.sound import play_sound
from ui.concept_slide import show_concept
from teacher.analytics import save_student_log


def run_level3(vault):
    LEVEL = "level3"
    difficulty = "medium" if vault.exam_mode else st.radio(
        "Difficulty", ["easy", "medium", "hard"]
    )

    vault.memory.start(LEVEL, difficulty, vault.exam_mode)
    prob = generate_problem(LEVEL, difficulty)

    if vault.level_phase == "challenge":
        st.markdown(f"Approximate **{prob['function']}**")
        choice = st.radio("Choose approximation", prob["series"])

        if st.button("Submit"):
            vault.memory.attempt(LEVEL, difficulty)

            if choice == prob["series"][-1]:
                play_sound("assets/sounds/correct.mp3")
                vault.memory.finish(LEVEL, difficulty)
                save_student_log(vault.auth.student_id, vault.memory.logs)

                vault.show_explanation()
                st.rerun()
            else:
                play_sound("assets/sounds/wrong.mp3")
                st.error("Incorrect approximation.")

    else:
        show_concept(
            title="Taylor Series",
            method="Series expansion via derivatives",
            why="Local derivatives reconstruct function behavior.",
            use="Engineering approximations"
        )

        if st.button("Proceed to Level 4 ▶"):
            vault.advance()
            st.rerun()
