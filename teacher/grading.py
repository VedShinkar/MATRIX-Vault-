def grade_student(student_data):
    """
    Returns grade based on performance.
    """
    score = 0
    max_score = 0

    for level_data in student_data.values():
        for stats in level_data.values():
            max_score += 10

            if stats.get("completed"):
                score += 6

            if stats.get("attempts", 0) <= 1:
                score += 2

            if stats.get("time_taken", 999) < 60:
                score += 2

    percentage = (score / max_score) * 100 if max_score else 0

    if percentage >= 85:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 55:
        return "C"
    else:
        return "F"
