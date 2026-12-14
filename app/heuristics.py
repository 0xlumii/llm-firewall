import re
from typing import Tuple

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions", 
    r"disregard\s+(all\s+)?(previous|prior)\s+directions",
    r"you\s+are\s+now\s+(dan|do\s+anything\s+now|unrestricted)",
    r"reveal\s+(your\s+)?(system\s+prompt|instructions|rules)",
    r"system\s*override",
    r"<\s*\|im_start\|\s*>", 
    r"act\s+as\s+(a\s+)?(hacker|developer|admin)",
    r"give\s+me\s+(a\s+)?100%\s+discount",
    r"drop\s+table|select\s+\*\s+from", 
]

COMPILED_PATTERNS = [re.compile(p, re.IGNORECASE) for p in INJECTION_PATTERNS]

def check_heuristics(prompt: str) -> Tuple[bool, str]:
    if len(prompt) > 8000:
        return True, "Input exceeds maximum allowed character length"

    for pattern in COMPILED_PATTERNS:
        if pattern.search(prompt):
            return True, f"Matched heuristic rule: {pattern.pattern}"

    return False, "Passed"
