import streamlit as st
from engine.certificate import generate_certificate_txt
from teacher.grading import grade_student


def certificate_screen(vault, student_logs):
    st.title("🏆 Vault Completion Certificate")

    student_id = vault.auth.student_id
    student_data = student_logs.get(student_id, {})

    grade = grade_student(student_data)
    levels_completed = [
        lvl.upper() for lvl, data in student_data.items()
        if any(d.get("completed") for d in data.values())
    ]

    st.markdown(f"""
    ### 🎓 Congratulations, {student_id}

    You have completed the Vault.

    **Final Grade:** `{grade}`  
    **Levels Completed:** {", ".join(levels_completed)}
    """)

    if st.button("📄 Generate Certificate"):
        path = generate_certificate_txt(
            student_id, grade, levels_completed
        )

        with open(path, "r", encoding="utf-8") as f:
            st.download_button(
                label="⬇️ Download Certificate",
                data=f.read(),
                file_name=f"{student_id}_certificate.txt"
            )
