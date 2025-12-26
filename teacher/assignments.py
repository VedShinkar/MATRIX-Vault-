import json
import os

ASSIGNMENT_FILE = "data/assignments.json"


def _ensure_file():
    """
    Ensures assignments.json exists and is valid.
    """
    os.makedirs("data", exist_ok=True)

    if not os.path.exists(ASSIGNMENT_FILE):
        with open(ASSIGNMENT_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)


def load_assignments():
    """
    Load all assignments safely.
    """
    _ensure_file()

    try:
        with open(ASSIGNMENT_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        return []


def save_assignment(title, levels, exam_mode):
    """
    Save a new assignment created by the teacher.
    """
    _ensure_file()

    assignments = load_assignments()

    assignment = {
        "title": title,
        "levels": levels,
        "exam_mode": exam_mode
    }

    assignments.append(assignment)

    with open(ASSIGNMENT_FILE, "w", encoding="utf-8") as f:
        json.dump(assignments, f, indent=4)
