def clean(s):
    return s.replace(" ", "").lower()

def validate_text(user, correct):
    return clean(user) == clean(correct)

def validate_numeric(user, correct, tol=1e-3):
    return abs(float(user) - float(correct)) < tol
