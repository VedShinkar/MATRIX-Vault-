import streamlit as st
from engine.difficulty import generate_problem
from ui.sound import play_sound
from ui.concept_slide import show_concept
from teacher.analytics import save_student_log


def normalize(s):
    return s.replace(" ", "").replace("*", "").lower()


def run_level4(vault):
    LEVEL = "level4"
    difficulty = "medium" if vault.exam_mode else st.radio(
        "Difficulty", ["easy", "medium", "hard"]
    )

    vault.memory.start(LEVEL, difficulty, vault.exam_mode)
    key = f"{LEVEL}_{difficulty}"

    if key not in st.session_state:
        st.session_state[key] = generate_problem(LEVEL, difficulty)

    prob = st.session_state[key]

    if vault.level_phase == "challenge":
        st.markdown(f"**f(x) = {prob['function']}**")
        d1 = st.text_input("First derivative")
        d2 = st.text_input("Second derivative")

        if st.button("Submit"):
            vault.memory.attempt(LEVEL, difficulty)

            if normalize(d1) == normalize(prob["first_derivative"]) and \
               normalize(d2) == normalize(prob["second_derivative"]):
                play_sound("assets/sounds/correct.mp3")
                vault.memory.finish(LEVEL, difficulty)
                save_student_log(vault.auth.student_id, vault.memory.logs)

                del st.session_state[key]
                vault.show_explanation()
                st.rerun()
            else:
                play_sound("assets/sounds/wrong.mp3")
                st.error("Incorrect derivatives.")

    else:
        show_concept(
            title="Differentiation",
            method="Successive derivatives",
            why="Each derivative reveals deeper motion structure.",
            use="Physics, kinematics, control"
        )

        if st.button("Proceed to Level 5 ▶"):
            vault.advance()
            st.rerun()
