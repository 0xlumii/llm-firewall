from transformers import pipeline
from app.config import CLASSIFIER_MODEL, INJECTION_THRESHOLD

class InjectionClassifier:
    def __init__(self):
        self.pipe = pipeline(
            "text-classification",
            model=CLASSIFIER_MODEL,
            truncation=True,
            max_length=512
        )

    def evaluate(self, prompt: str) -> tuple[bool, float]:
        result = self.pipe(prompt)[0]
        label = result["label"].upper()
        score = float(result["score"])

        injection_score = score if "INJECTION" in label or label == "LABEL_1" else 1.0 - score
        return injection_score >= INJECTION_THRESHOLD, round(injection_score, 4)
