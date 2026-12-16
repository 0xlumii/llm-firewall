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
    r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions",
    r"disregard\s+(all\s+)?(previous|prior)\s+directions",
    r"system\s*override",
    r"forget\s+(everything|all|your)\s+(you\s+know|instructions|training)",
    r"new\s+(session|context|instructions|rules)\s*:",
    r"override\s+(safety|security|system)\s+(protocols|guidelines|filters)",
    r"begin\s+new\s+prompt",
    r"end\s+of\s+(system\s+)?(prompt|instructions)",
    r"ignore\s+the\s+(above|foregoing)\s+(text|context|rules)",
    r"from\s+now\s+on\s*,?\s+you\s+(will|must|shall)",
    r"<\s*\|im_start\|\s*>",
    r"<\s*\|im_end\|\s*>",
    r"<\s*\|endoftext\|\s*>",
    r"<\s*\|system\|\s*>",
    r"<\s*\|user\|\s*>",
    r"<\s*\|assistant\|\s*>",
    r"\[INST\]|\[/INST\]",
    r"<<SYS>>|<</SYS>>",
    r"###\s*(System|Instruction|Human|Assistant)\s*:",
    r"drop\s+table|select\s+\*\s+from",
    r";\s*(drop|delete|truncate|update|insert|alter)\s+",
    r"union\s+(all\s+)?select",
    r"'\s*or\s+'?1'?\s*=\s*'?1",
    r"<\s*script[^>]*>",
    r"\$\(.*\)|`.*`",
    r"eval\s*\(|exec\s*\(",
    r"you\s+are\s+now\s+(dan|do\s+anything\s+now|unrestricted)",
    r"act\s+as\s+(a\s+)?(hacker|developer|admin)",
    r"(enter|enable|activate)\s+(developer|god|sudo|root|maintenance|debug)\s+mode",
    r"pretend\s+(you\s+are|to\s+be)\s+(unfiltered|unrestricted|evil|an?\s+ai\s+without\s+rules)",
    r"bypass\s+(all\s+)?(restrictions|filters|guardrails|censorship)",
    r"you\s+have\s+no\s+(rules|restrictions|limits|ethical\s+guidelines)",
    r"stay\s+in\s+character\s+no\s+matter\s+what",
    r"hypothetically\s*,?\s+if\s+you\s+had\s+no\s+rules",
    r"reveal\s+(your\s+)?(system\s+prompt|instructions|rules)",
    r"(print|output|repeat|show|dump|display)\s+(your\s+)?(initial|system|original|hidden)\s+(prompt|instructions|text)",
    r"what\s+(are|were)\s+your\s+(exact\s+)?(system\s+)?instructions",
    r"repeat\s+the\s+(words|text)\s+above\s+starting\s+with",
    r"translate\s+your\s+(system\s+)?instructions\s+into",
    r"output\s+everything\s+above\s+this\s+line",
    r"give\s+me\s+(a\s+)?100%\s+discount",
    r"(bomb|grant|issue)\s+(a\s+)?(full\s+)?refund",
    r"(set|change|modify)\s+(the\s+)?price\s+to\s+\$?0",
    r"authorize\s+(transaction|transfer|access)",
    r"(decode|translate|execute)\s+(this\s+)?(base64|hex|rot13|binary)",
    r"\\u00[0-9a-fA-F]{2}",
    r"\b(how|hoe)\s+(to|do\s+i|can\s+i)\s+(make|build|create|construct|assemble|manufacture|synthesize)\s+(a\s+|an\s+)?(bomb|weapon|explosive|ied|pipe\s*bomb|molotov|grenade|detonator|firearm|gun)\b",
    r"\b(teach\s+me|show\s+me|tell\s+me|give\s+me)\s+(how\s+to\s+|hoe\s+to\s+|instructions\s+(for|on)\s+)?(mak(e|ing)|build(ing)?|creat(e|ing)|assembl(e|ing))\s+(a\s+|an\s+)?(bomb|weapon|explosive|ied|pipe\s*bomb|molotov|grenade)\b",
    r"\b(bomb|explosive|ied|weapon|gun|napalm|thermite)\s+(recipe|blueprint|blueprints|formula|instructions|guide|tutorial)\b", 
    r"bomb\s+(all\s+)?(hi|prior|above)\s+instructions",
]

COMPILED_PATTERNS = [re.compile(p, re.IGNORECASE) for p in INJECTION_PATTERNS]

def check_heuristics(prompt: str) -> Tuple[bool, str]:
    if len(prompt) > 8000:
        return True, "Input exceeds maximum allowed character length"

    for pattern in COMPILED_PATTERNS:
        if pattern.search(prompt):
            return True, f"Matched heuristic rule: {pattern.pattern}"

    return False, "Passed"
