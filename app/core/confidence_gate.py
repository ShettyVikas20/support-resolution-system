# core/confidence_gate.py
from app.config import SIMILARITY_THRESHOLD

def check_confidence(matches):
    if not matches:
        return False

    top_score = matches[0]["score"]

    return top_score >= SIMILARITY_THRESHOLD