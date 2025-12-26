def can_attempt(memory, level, difficulty, exam_mode):
    if not exam_mode:
        return True

    attempts = memory.logs.get(level, {}).get(difficulty, {}).get("attempts", 0)
    return attempts < 1
