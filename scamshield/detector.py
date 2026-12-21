"""Combine rule-based signals with the ML model into one verdict."""
from functools import lru_cache

from . import rules


@lru_cache(maxsize=1)
def _model():
    try:
        from .model import load_or_train
        return load_or_train()
    except Exception:  # model optional - fall back to rules only
        return None


def analyze(text, use_model=True):
    """Return {'verdict', 'score', 'reasons', 'rule_score', 'ml_score'} for a message."""
    rule_score, reasons = rules.score(text)
    ml_score = None
    model = _model() if use_model else None
    if model is not None:
        classes = list(model.classes_)
        ml_score = float(model.predict_proba([text])[0][classes.index("scam")])
    final = rule_score if ml_score is None else 0.5 * rule_score + 0.5 * ml_score
    if final >= 0.55:
        verdict = "SCAM"
    elif final >= 0.35:
        verdict = "SUSPICIOUS"
    else:
        verdict = "LIKELY SAFE"
    return {
        "verdict": verdict,
        "score": round(final, 3),
        "rule_score": round(rule_score, 3),
        "ml_score": None if ml_score is None else round(ml_score, 3),
        "reasons": reasons,
    }
