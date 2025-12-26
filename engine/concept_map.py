CONCEPT_MAP = {
    "level1": "Linear Independence",
    "level2": "Invariant Directions",
    "level3": "Local Approximation",
    "level4": "Rates of Change",
    "level5": "Change with Moving Boundaries",
    "level6": "Decomposition of Systems",
    "level7": "Conservation Laws"
}

def get_concept(level_id):
    return CONCEPT_MAP.get(level_id, "Unknown Concept")
