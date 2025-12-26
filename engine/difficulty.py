import sympy as sp

def _level1_rank(difficulty):
    if difficulty == "easy":
        M = sp.Matrix([[1,2,3],
                       [2,5,8],
                       [3,8,13]])
    elif difficulty == "medium":
        M = sp.Matrix([[2,-1,1],
                       [1,0,1],
                       [3,-1,2]])
    else:
        M = sp.Matrix([[1,2,3,4],
                       [2,4,6,8],
                       [1,1,1,1],
                       [3,5,7,9]])
    return {"matrix": M.tolist(), "answer": M.rank()}

def _level2_eigen(difficulty):
    if difficulty == "easy":
        M = sp.Matrix([[1,0,0],
                       [0,2,0],
                       [0,0,4]])
    elif difficulty == "medium":
        M = sp.Matrix([[3,1,2],
                       [0,2,1],
                       [0,0,1]])
    else:
        M = sp.Matrix([[2,1,1],
                       [1,2,1],
                       [1,1,2]])
    return {"matrix": M.tolist(),
            "eigenvalues": sorted([round(float(v),3) for v in M.eigenvals()])}

def _level3_taylor(difficulty):
    if difficulty == "easy":
        return {"function":"exp(x)",
                "about":0,
                "series":["1","1+x"],
                "correct_order":1}
    elif difficulty == "medium":
        return {"function":"sin(x)",
                "about":0,
                "series":["x","x-x^3/6"],
                "correct_order":3}
    else:
        return {"function":"ln(1+x)",
                "about":0,
                "series":["x-x^2/2","x-x^2/2+x^3/3"],
                "correct_order":3}

import random

def _level4_derivatives(difficulty):
    problems = {
        "easy": [
            {
                "function": "x^2",
                "first_derivative": "2x",
                "second_derivative": "2"
            },
            {
                "function": "3x",
                "first_derivative": "3",
                "second_derivative": "0"
            }
        ],
        "medium": [
            {
                "function": "x^3 + 2x",
                "first_derivative": "3x^2 + 2",
                "second_derivative": "6x"
            },
            {
                "function": "2x^2 - x",
                "first_derivative": "4x - 1",
                "second_derivative": "4"
            }
        ],
        "hard": [
            {
                "function": "x^4 - 3x^2",
                "first_derivative": "4x^3 - 6x",
                "second_derivative": "12x^2 - 6"
            },
            {
                "function": "x^3 - x^2 + x",
                "first_derivative": "3x^2 - 2x + 1",
                "second_derivative": "6x - 2"
            }
        ]
    }

    return random.choice(problems[difficulty])

def _level5_leibniz(difficulty):
    if difficulty == "easy":
        return {"integrand":"x+t",
                "lower":"0",
                "upper":"x",
                "answer":"x+x"}
    elif difficulty == "medium":
        return {"integrand":"x*t",
                "lower":"0",
                "upper":"x",
                "answer":"x^2/2+x^2"}
    else:
        return {"integrand":"x^2+t",
                "lower":"x",
                "upper":"2x",
                "answer":"2x^2+4x-x"}

def _level6_partial(difficulty):
    if difficulty == "easy":
        return {"expression":"1/(x*(x+1))",
                "answer":"1/x-1/(x+1)"}
    elif difficulty == "medium":
        return {"expression":"3/(x*(x+2))",
                "answer":"3/2*(1/x-1/(x+2))"}
    else:
        return {"expression":"(2x+1)/(x*(x+1))",
                "answer":"1/x+1/(x+1)"}

def _level7_exact(difficulty):
    if difficulty == "easy":
        return {"M":"2x","N":"2y",
                "exact":True}
    elif difficulty == "medium":
        return {"M":"y+2x","N":"x+2y",
                "exact":True}
    else:
        return {"M":"y","N":"x^2",
                "exact":False}

def generate_problem(level_id, difficulty):
    return {
        "level1": _level1_rank,
        "level2": _level2_eigen,
        "level3": _level3_taylor,
        "level4": _level4_derivatives,
        "level5": _level5_leibniz,
        "level6": _level6_partial,
        "level7": _level7_exact
    }[level_id](difficulty)

