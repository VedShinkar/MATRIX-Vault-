import streamlit as st
from engine.difficulty import generate_problem
from ui.sound import play_sound
from ui.concept_slide import show_concept
from teacher.analytics import save_student_log


def normalize(s):
    return s.replace(" ", "").lower()


def run_level5(vault):
    LEVEL = "level5"
    difficulty = "medium" if vault.exam_mode else st.radio(
        "Difficulty", ["easy", "medium", "hard"]
    )

    vault.memory.start(LEVEL, difficulty, vault.exam_mode)
    key = f"{LEVEL}_{difficulty}"

    if key not in st.session_state:
        st.session_state[key] = generate_problem(LEVEL, difficulty)

    prob = st.session_state[key]

    if vault.level_phase == "challenge":
        st.latex(
            rf"\frac{{d}}{{dx}}\int_{{{prob['lower']}}}^{{{prob['upper']}}} {prob['integrand']} dt"
        )

        ans = st.text_input("Result")

        if st.button("Submit"):
            vault.memory.attempt(LEVEL, difficulty)

            if normalize(ans) == normalize(prob["answer"]):
                play_sound("assets/sounds/correct.mp3")
                vault.memory.finish(LEVEL, difficulty)
                save_student_log(vault.auth.student_id, vault.memory.logs)

                del st.session_state[key]
                vault.show_explanation()
                st.rerun()
            else:
                play_sound("assets/sounds/wrong.mp3")
                st.error("Incorrect result.")

    else:
        show_concept(
            title="Leibniz Rule",
            method="Differentiation under integral sign",
            why="Moving boundaries distribute derivatives.",
            use="Thermodynamics, fluid flow"
        )

        if st.button("Proceed to Level 6 ▶"):
            vault.advance()
            st.rerun()
