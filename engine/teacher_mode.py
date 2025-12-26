def teacher_matrix_input(matrix):
    import sympy as sp
    return sp.Matrix(matrix).rank()

def teacher_check(user_answer, correct_answer):
    return user_answer == correct_answer
