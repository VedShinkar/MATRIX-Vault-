from datetime import datetime
import os


def generate_certificate_txt(student_id, grade, levels_completed):
    os.makedirs("data/certificates", exist_ok=True)

    date = datetime.now().strftime("%d %B %Y")
    filename = f"data/certificates/{student_id}_certificate.txt"

    content = f"""
------------------------------------------------------------
           PIMPRI CHINCHWAD COLLEGE OF ENGINEERING
------------------------------------------------------------

Subject: Learning Algebra Using Conceptualization (LAUC)

This is to certify that

        Student PRN: {student_id}

has successfully completed the interactive learning experience

        "MATRiX — The Vault of Fundamental Laws"

Levels Completed: {', '.join(levels_completed)}

Final Grade Awarded: {grade}

Date of Completion: {date}

------------------------------------------------------------
Course Instructor: Prof. Sujata Bhamre
------------------------------------------------------------

"Knowledge Brings Freedom"
"""

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    return filename
