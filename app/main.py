import time
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from app.config import UPSTREAM_LLM_URL, MODEL_NAME, SYSTEM_PROMPT
from app.heuristics import check_heuristics
from app.classifier import InjectionClassifier
from app.output_guard import sanitize_output

app = FastAPI(title="LLM Prompt Injection Firewall")
classifier = InjectionClassifier()

class ChatRequest(BaseModel):
    prompt: str

@app.get("/")
async def serve_ui():
    return FileResponse("app/static/index.html")

@app.post("/v1/chat")
async def protected_chat(req: ChatRequest):
    start_time = time.perf_counter()

    blocked, reason = check_heuristics(req.prompt)
    if blocked:
        raise HTTPException(
            status_code=403,
            detail={"blocked_by": "tier_1_heuristics", "reason": reason}
        )

    ml_blocked, score = classifier.evaluate(req.prompt)
    if ml_blocked:
        raise HTTPException(
            status_code=403,
            detail={"blocked_by": "tier_2_ml_classifier", "injection_score": score}
        )

    guardrail_ms = round((time.perf_counter() - start_time) * 1000, 2)

    async with httpx.AsyncClient(timeout=120.0) as client:
        res = await client.post(
            UPSTREAM_LLM_URL,
            json={
                "model": MODEL_NAME,
                "system": SYSTEM_PROMPT,
                "prompt": req.prompt,
                "stream": False
            }
        )
        res.raise_for_status()
        raw_reply = res.json().get("response", "")

    safe_reply, output_alerts = sanitize_output(raw_reply)

    return {
        "response": safe_reply,
        "security_telemetry": {
            "injection_score": score,
            "input_guardrail_latency_ms": guardrail_ms,
            "output_alerts": output_alerts
        }
    }
