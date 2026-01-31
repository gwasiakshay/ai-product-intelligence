🧠 AI Product Intelligence System

An end-to-end AI-powered product feedback analysis system that classifies feedback, determines priority, and automatically routes actions using FastAPI, LLMs, n8n automation, and a Streamlit frontend.

This project demonstrates how AI can be integrated into real-world product workflows — from user input → AI analysis → automation → logging.

🚀 Features

✅ AI-powered feedback analysis
✅ Sentiment & priority classification
✅ Decision engine for action routing
✅ n8n-based workflow automation
✅ Slack alert integration
✅ Google Sheets logging
✅ Streamlit frontend
✅ FastAPI backend
✅ Production-style architecture

🧩 System Architecture
Frontend (Streamlit)
        ↓
Backend API (FastAPI)
        ↓
AI Engine (LLM)
        ↓
Decision Engine
        ↓
n8n Webhook
        ↓
┌───────────────┬───────────────┐
│ Slack Alerts  │ Google Sheets │
└───────────────┴───────────────┘

📁 Project Structure
ai-product-intelligence/
│
├── backend/
│   ├── app.py                 # FastAPI entry point
│   ├── ai_engine.py           # LLM analysis logic
│   ├── classifier.py          # Output parsing
│   ├── decision_engine.py     # Decision rules
│   ├── config.py              # API & env config
│
├── frontend/
│   ├── app.py                 # Streamlit UI
│
├── workflows/
│   ├── My workflow.json      # Automation workflow
|   ├── Workflow.png
│
├── data/
│   ├── logs.csv               # Sample output (optional)
│
├── .env.example
├── requirements.txt
├── README.md

⚙️ How It Works
1️⃣ User Input (Frontend)

User submits feedback via Streamlit UI.

2️⃣ AI Processing (Backend)

FastAPI:

Sends text to LLM

Extracts:

Category

Sentiment

Priority

Suggested Action

Applies decision logic

3️⃣ Automation (n8n)

Based on decision:

🚨 Urgent → Slack alert

📝 Log → Google Sheets

📊 All data stored for analysis

4️⃣ Result Display

Frontend displays:

Analysis result

Decision

Confidence score

🖥️ Running the Project
1. Clone Repo
git clone https://github.com/gwasiakshay/ai-product-intelligence.git
cd ai-product-intelligence

2. Setup Backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload

3. Run Frontend
cd frontend
streamlit run app.py

4. Start n8n
n8n start

🔗 Example API Output
{
  "analysis": {
    "category": "Feedback",
    "sentiment": "Positive",
    "priority": "Low",
    "suggested_action": "Continue monitoring app performance"
  },
  "decision": {
    "final_action": "log",
    "confidence": 0.9
  }
}

🧠 Tech Stack
Layer	Technology
Frontend	Streamlit
Backend	FastAPI
AI	LLM (OpenRouter / OpenAI)
Automation	n8n
Notifications	Slack Webhook
Storage	Google Sheets
Language	Python
Deployment	Local / Docker-ready
🚀 Planned Enhancements
🔹 1. SQLite Database Logging

Replace Google Sheets

Enable analytics & filtering

Prepare for production scaling

🔹 2. Analytics Dashboard

Feedback trends

Sentiment distribution

Priority heatmap

Time-based analysis

🔹 3. n8n Production Webhook

Remove manual execution

Fully automated pipeline

Real-time event processing

🎯 Why This Project Matters

This project demonstrates:

✅ AI + automation integration
✅ Backend API design
✅ Workflow automation
✅ Decision-based systems
✅ Product thinking
✅ Real-world SaaS architecture

Perfect for:

AI Product Intern roles

Automation Engineer roles

AI/ML Internships

No-code / low-code product teams

📌 Author

Akshay Gwasikoti
AI | Automation | Product Systems
📍 India