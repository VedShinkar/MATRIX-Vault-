import json
import os

MAP_FILE = "data/assignment_map.json"


def _ensure_map():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(MAP_FILE):
        with open(MAP_FILE, "w") as f:
            json.dump({}, f)


def assign_to_student(student_id, assignment_index):
    _ensure_map()

    with open(MAP_FILE, "r") as f:
        data = json.load(f)

    data[student_id] = assignment_index

    with open(MAP_FILE, "w") as f:
        json.dump(data, f, indent=4)


def get_student_assignment(student_id):
    _ensure_map()

    with open(MAP_FILE, "r") as f:
        data = json.load(f)

    return data.get(student_id)
