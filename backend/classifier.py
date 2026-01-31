import json


def parse_ai_response(ai_response: str):
    try:
        # Sometimes model returns extra text — extract JSON
        start = ai_response.find("{")
        end = ai_response.rfind("}") + 1
        json_str = ai_response[start:end]

        return json.loads(json_str)

    except Exception as e:
        return {
            "category": "Unknown",
            "sentiment": "Unknown",
            "priority": "Low",
            "suggested_action": "Manual review required",
        }
