import csv
from teacher.analytics import load_student_logs

def export_csv(filename="student_report.csv"):
    data = load_student_logs()

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Student ID", "Level", "Difficulty",
            "Attempts", "Hints", "Time Taken", "Exam Mode"
        ])

        for sid, levels in data.items():
            for lvl, diffs in levels.items():
                for d, stats in diffs.items():
                    writer.writerow([
                        sid, lvl, d,
                        stats["attempts"],
                        stats["hints"],
                        round(stats["time_taken"], 2),
                        stats["exam_mode"]
                    ])
