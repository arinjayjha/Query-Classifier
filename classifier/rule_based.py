from typing import Tuple
import re
from .utils import normalize, keyword_hit_count

RULES = {
    "billing": {
        "keywords": [
            "invoice", "refund", "payment", "charged", "receipt", "billing",
            "credit card", "debit", "gst", "tax", "overcharged", "price", "pricing"
        ],
        "regex": [
            r"\b(invoice|receipt)\b\s*(missing|not (received|sent))",
            r"\b(refund|chargeback)\b",
            r"\bover(-|\s)?charge(d)?\b",
        ],
        "weight": 1.0
    },
    "technical_issue": {
        "keywords": [
            "error", "bug", "issue", "not working", "crash", "fails", "hangs",
            "timeout", "latency", "slow", "down", "server error", "500", "404"
        ],
        "regex": [
            r"\b(error\s*\d{3}|5\d{2}|4\d{2})\b",
            r"\b(crash(ed|es)?|freez(e|ing)|hangs?)\b",
        ],
        "weight": 1.0
    },
    "login_issue": {
        "keywords": [
            "login", "log in", "sign in", "signin", "password", "otp",
            "authentication", "2fa", "mfa", "locked out", "reset password"
        ],
        "regex": [
            r"\b(reset|forgot)\s+(my\s+)?password\b",
            r"\b(otp|one[-\s]?time\s?password)\b",
        ],
        "weight": 1.1
    },
    "account_management": {
        "keywords": [
            "profile", "subscription", "plan", "upgrade", "downgrade",
            "cancel account", "delete account", "change email", "update email",
            "update phone", "close account"
        ],
        "regex": [
            r"\b(cancel|close|delete)\s+(my\s+)?account\b",
            r"\b(change|update)\s+(email|phone|number|address)\b",
        ],
        "weight": 0.9
    },
    "product_information": {
        "keywords": [
            "feature", "roadmap", "documentation", "docs", "api", "integration",
            "pricing details", "trial", "demo", "how to", "guide", "tutorial"
        ],
        "regex": [
            r"\b(how\s+do\s+i|how\s+to)\b",
            r"\b(api|sdk|webhook)s?\b",
        ],
        "weight": 0.8
    },
    "feedback": {
        "keywords": [
            "feedback", "suggestion", "feature request", "request", "improve",
            "love", "hate", "like", "dislike", "complaint"
        ],
        "regex": [
            r"\b(feature\s+request|suggestion)\b",
        ],
        "weight": 0.7
    },
}

DEFAULT_LABEL = "other"

def score_category(text: str, cat_rules: dict) -> float:
    k_hits = keyword_hit_count(text, cat_rules.get("keywords", []))
    r_hits = 0
    for pattern in cat_rules.get("regex", []):
        if re.search(pattern, text):
            r_hits += 1
    base = k_hits + 1.5 * r_hits
    weight = cat_rules.get("weight", 1.0)
    return base * weight

def classify_with_rules(query: str) -> Tuple[str, float, dict]:
    text = query.strip().lower()
    if not text:
        return DEFAULT_LABEL, 0.0, {"reason": "empty text"}

    scores = {}
    for label, cat_rules in RULES.items():
        scores[label] = score_category(text, cat_rules)

    sorted_items = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top_label, top_score = sorted_items[0]
    second_score = sorted_items[1][1] if len(sorted_items) > 1 else 0.0

    if top_score <= 0:
        confidence = 0.0
    else:
        margin = top_score - second_score
        confidence = min(1.0, max(0.0, margin / (top_score + 1e-6)))

    if top_score < 1.0:
        confidence *= 0.4

    trace = {
        "scores": {k: float(v) for k, v in scores.items()},
        "top_score": float(top_score),
        "second_score": float(second_score),
        "margin": float(top_score - second_score),
        "normalized_text": text
    }
    return (top_label if top_score > 0 else DEFAULT_LABEL, float(confidence), trace)
