from fastapi import FastAPI
from pydantic import BaseModel
import requests

from backend.ai_engine import analyze_text
from backend.classifier import parse_ai_response
from backend.decision_engine import apply_decision_logic

# -------------------
# App Setup
# -------------------
app = FastAPI(title="AI Product Intelligence API")

# -------------------
# Config
# -------------------
N8N_WEBHOOK_URL = "http://localhost:5678/webhook-test/ai-analyze"


# -------------------
# Models
# -------------------
class InputData(BaseModel):
    text: str


# -------------------
# Routes
# -------------------
@app.post("/analyze")
def analyze_input(data: InputData):
    # 1️⃣ Run AI analysis
    ai_result = analyze_text(data.text)
    parsed = parse_ai_response(ai_result)

    # 2️⃣ Apply decision logic
    decision = apply_decision_logic(parsed)

    # 3️⃣ Send to n8n
    payload = {"analysis": parsed, "decision": decision}

    try:
        requests.post(N8N_WEBHOOK_URL, json=payload, timeout=5)
        print("✅ Sent data to n8n")
    except Exception as e:
        print("⚠️ Failed to send data to n8n:", e)

    # 4️⃣ Return response to frontend
    return {"analysis": parsed, "decision": decision}
