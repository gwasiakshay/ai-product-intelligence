import streamlit as st
import requests

API_URL = "http://localhost:8000/analyze"

st.set_page_config(page_title="AI Product Intelligence", layout="centered")

st.title("🧠 AI Product Intelligence")
st.write("Analyze product feedback using AI + automation")

text = st.text_area(
    "Enter product feedback",
    placeholder="e.g. The onboarding process is confusing and slow...",
)

if st.button("Analyze"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        with st.spinner("Analyzing..."):
            response = requests.post(API_URL, json={"text": text})

            if response.status_code == 200:
                data = response.json()

                st.subheader("📊 Analysis Result")
                st.json(data)

                st.success("✅ Sent to automation pipeline")
            else:
                st.error("❌ API Error")
