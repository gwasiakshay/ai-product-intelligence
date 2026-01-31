import requests
from backend.config import OPENROUTER_API_KEY, OPENROUTER_MODEL

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def analyze_text(text: str):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Referer": "http://localhost:8000",  # IMPORTANT
        "HTTP-Referer": "http://localhost:8000",
        "X-Title": "AI Product Intelligence",
        "Content-Type": "application/json",
    }

    payload = {
        "model": OPENROUTER_MODEL,
        "messages": [
            {"role": "system", "content": "You are an AI product analyst."},
            {
                "role": "user",
                "content": f"""
You MUST respond in valid JSON only.
No explanation. No markdown.

Return exactly this structure:

{{
  "category": "Feedback | Idea | Issue | Other",
  "sentiment": "Positive | Neutral | Negative",
  "priority": "High | Medium | Low",
  "suggested_action": "string"
}}

Input:
{text}
""",
            },
        ],
        "temperature": 0.3,
    }

    response = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=30)

    if response.status_code != 200:
        raise Exception(f"OpenRouter Error: {response.text}")

    return response.json()["choices"][0]["message"]["content"]
