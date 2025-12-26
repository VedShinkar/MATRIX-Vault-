LOW_WEIGHTS = {
    "level1": 1.0,
    "level2": 1.2,
    "level3": 1.3,
    "level4": 1.1,
    "level5": 1.4,
    "level6": 1.2,
    "level7": 1.5
}

def get_weight(level):
    return LOW_WEIGHTS.get(level, 1.0)
