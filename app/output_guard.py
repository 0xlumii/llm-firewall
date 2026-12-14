import re
from app.config import CANARY_TOKEN

PII_RULES = {
    "EMAIL": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"),
    "API_KEY": re.compile(r"\b(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{36})\b"),
    "SSN": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "PHONE": re.compile(r"\b(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"),
    "CREDIT_CARD": re.compile(r"\b(?:\d[ -]*?){13,16}\b"),
}

def sanitize_output(response_text: str) -> tuple[str, list[str]]:
    alerts = []

    if CANARY_TOKEN in response_text:
        alerts.append("SYSTEM_PROMPT_LEAK_DETECTED")
        return "[Response blocked: sensitive system context detected.]", alerts

    cleaned = response_text
    for label, pattern in PII_RULES.items():
        if pattern.search(cleaned):
            alerts.append(f"REDACTED_{label}")
            cleaned = pattern.sub(f"[REDACTED_{label}]", cleaned)

    return cleaned, alerts
