import streamlit as st
import pandas as pd

from teacher.assignments import load_assignments, save_assignment
from teacher.assignment_map import assign_to_student
from teacher.analytics import load_student_logs, export_csv
from teacher.grading import grade_student


def teacher_dashboard():
    st.title("Teacher Dashboard")

    tab1, tab2 = st.tabs(["📘 Assignment Builder", "📊 Student Analytics"])

    # =====================================================
    # TAB 1 — ASSIGNMENT BUILDER
    # =====================================================
    with tab1:
        st.subheader("Create Assignment")

        title = st.text_input("Assignment Title")

        levels = st.multiselect(
            "Select Levels",
            ["level1", "level2", "level3", "level4", "level5", "level6", "level7"]
        )

        exam_mode = st.checkbox("Enable Exam Mode")

        if st.button("Create Assignment"):
            if not title or not levels:
                st.warning("Please enter title and select levels.")
            else:
                # ✅ CORRECT FUNCTION CALL
                save_assignment(
                    title=title,
                    levels=levels,
                    exam_mode=exam_mode
                )
                st.success("Assignment created successfully.")
                st.rerun()

        st.divider()
        st.subheader("Assign Assignment to Student")

        assignments = load_assignments()

        if not assignments:
            st.info("No assignments available.")
        else:
            student_id = st.text_input("Student ID (PRN)")

            assignment_index = st.selectbox(
                "Select Assignment",
                range(len(assignments)),
                format_func=lambda i: assignments[i].get(
                    "title", f"Assignment {i+1}"
                )
            )

            if st.button("Assign"):
                if not student_id:
                    st.warning("Enter valid Student ID.")
                else:
                    assign_to_student(student_id, assignment_index)
                    st.success(f"Assignment assigned to {student_id}")

    # =====================================================
    # TAB 2 — STUDENT ANALYTICS
    # =====================================================
    with tab2:
        st.subheader("Student Performance Analytics")

        logs = load_student_logs()

        if not logs:
            st.info("No student data available.")
            return

        student_id = st.selectbox("Select Student", list(logs.keys()))
        student_data = logs[student_id]

        st.markdown(f"## 📘 Performance Report — {student_id}")

        ALL_LEVELS = [
            "level1", "level2", "level3",
            "level4", "level5", "level6", "level7"
        ]

        # -------------------------------
        # PER-LEVEL DETAILS
        # -------------------------------
        for level in ALL_LEVELS:
            with st.expander(level.upper()):
                level_data = student_data.get(level)

                if not level_data:
                    st.info("Not attempted yet.")
                    continue

                for difficulty, stats in level_data.items():
                    st.markdown(f"### Difficulty: {difficulty.capitalize()}")
                    st.write(f"Attempts: {stats.get('attempts', 0)}")
                    st.write(f"Hints Used: {stats.get('hints', 0)}")
                    st.write(f"Time Taken: {round(stats.get('time_taken', 0), 2)} seconds")
                    st.write(f"Completed: {stats.get('completed', False)}")
                    st.write(f"Exam Mode: {stats.get('exam_mode', False)}")
                    st.divider()

        # -------------------------------
        # GRAPH DATA
        # -------------------------------
        rows = []
        for level, level_data in student_data.items():
            for diff, stats in level_data.items():
                rows.append({
                    "Level": level.upper(),
                    "Difficulty": diff,
                    "Attempts": stats.get("attempts", 0),
                    "Time Taken": stats.get("time_taken", 0),
                    "Completed": int(stats.get("completed", False))
                })

        df = pd.DataFrame(rows)

        st.divider()
        st.subheader("📊 Performance Graphs")

        if not df.empty:
            st.bar_chart(df.groupby("Level")["Attempts"].sum())
            st.line_chart(df.groupby("Level")["Time Taken"].sum())
        else:
            st.info("No data available for graphs.")

        # -------------------------------
        # AUTO GRADING
        # -------------------------------
        st.divider()
        st.subheader("🏆 Final Grade")

        grade = grade_student(student_data)

        st.markdown(f"### 🎓 **Grade Awarded: `{grade}`**")

        st.divider()

        if st.button("Download Analytics as CSV"):
            export_csv()
            st.success("Analytics exported successfully.")
