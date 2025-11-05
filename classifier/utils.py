import re
import os
from typing import List

def normalize(text: str) -> str:
    """Basic normalization: strip, lower, collapse whitespace."""
    if text is None:
        return ""
    t = text.strip().lower()
    t = re.sub(r"\s+", " ", t)
    return t

def keyword_hit_count(text: str, keywords: List[str]) -> int:
    """Count keyword hits using word-boundary search."""
    count = 0
    for kw in keywords:
        kw_norm = kw.lower().strip()
        if " " in kw_norm:
            if kw_norm in text:
                count += 1
        else:
            if re.search(rf"\b{re.escape(kw_norm)}\b", text):
                count += 1
    return count

def env_float(name: str, default: float) -> float:
    try:
        return float(os.getenv(name, default))
    except Exception:
        return default
