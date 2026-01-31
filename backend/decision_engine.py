def apply_decision_logic(data):
    action = "log"

    if data["priority"] == "High" and data["sentiment"] == "Negative":
        action = "urgent_review"
    elif data["category"] == "Idea":
        action = "send_to_product_team"

    return {"final_action": action, "confidence": 0.9}
