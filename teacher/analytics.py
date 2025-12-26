import json
import os
import csv
import pandas as pd
import streamlit as st

LOG_FILE = "data/student_logs.json"


# --------------------------------------------------
# INTERNAL HELPERS
# --------------------------------------------------
def _ensure_log_file():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            json.dump({}, f)


# --------------------------------------------------
# SAVE STUDENT LOG  (MERGE, DO NOT OVERWRITE)
# --------------------------------------------------
def save_student_log(student_id, memory_logs):
    """
    Merge new logs into existing student logs.
    """
    _ensure_log_file()

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        data = {}

    if student_id not in data:
        data[student_id] = {}

    # 🔑 MERGE LEVELS
    for level, level_data in memory_logs.items():
        if level not in data[student_id]:
            data[student_id][level] = level_data
        else:
            for diff, stats in level_data.items():
                data[student_id][level][diff] = stats

    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


# --------------------------------------------------
# LOAD STUDENT LOGS
# --------------------------------------------------
def load_student_logs():
    _ensure_log_file()
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}


# --------------------------------------------------
# EXPORT CSV
# --------------------------------------------------
def export_csv():
    logs = load_student_logs()
    rows = []

    for student, levels in logs.items():
        for level, diffs in levels.items():
            for diff, stats in diffs.items():
                rows.append({
                    "student": student,
                    "level": level,
                    "difficulty": diff,
                    "attempts": stats.get("attempts", 0),
                    "hints": stats.get("hints", 0),
                    "time_taken": round(stats.get("time_taken", 0), 2),
                    "completed": stats.get("completed", False),
                    "exam_mode": stats.get("exam_mode", False)
                })

    if not rows:
        return

    with open("data/student_analytics.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


# --------------------------------------------------
# AUTO-GRADING SYSTEM 🏆
# --------------------------------------------------
def compute_grade(student_data):
    scores = []

    for level, diffs in student_data.items():
        for diff, stats in diffs.items():
            score = 100
            score -= 10 * stats.get("attempts", 0)
            score -= 5 * stats.get("hints", 0)
            score -= min(stats.get("time_taken", 0) / 10, 20)

            if stats.get("exam_mode", False):
                score += 10

            scores.append(max(score, 0))

    if not scores:
        return "N/A", 0

    avg = sum(scores) / len(scores)

    if avg >= 90:
        grade = "A+"
    elif avg >= 80:
        grade = "A"
    elif avg >= 70:
        grade = "B"
    elif avg >= 60:
        grade = "C"
    else:
        grade = "D"

    return grade, round(avg, 2)


# --------------------------------------------------
# GRAPH VISUALIZATION 📊
# --------------------------------------------------
def show_analytics_graphs(student_data):
    rows = []

    for level, diffs in student_data.items():
        for diff, stats in diffs.items():
            rows.append({
                "Level": level.upper(),
                "Difficulty": diff,
                "Attempts": stats.get("attempts", 0),
                "Time Taken (s)": stats.get("time_taken", 0),
                "Exam Mode": "Yes" if stats.get("exam_mode", False) else "No"
            })

    if not rows:
        st.info("No data available for graphs.")
        return

    df = pd.DataFrame(rows)

    st.subheader("📊 Performance Analytics")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Average Attempts per Level**")
        st.bar_chart(df.groupby("Level")["Attempts"].mean())

    with col2:
        st.markdown("**Average Time per Level (seconds)**")
        st.bar_chart(df.groupby("Level")["Time Taken (s)"].mean())

    st.markdown("**Difficulty Distribution**")
    st.bar_chart(df["Difficulty"].value_counts())
