# core/router.py
from app.core.confidence_gate import check_confidence

def route(matches):
    if check_confidence(matches):
        return "grounded"
    return "fallback"