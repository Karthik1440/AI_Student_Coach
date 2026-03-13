import streamlit as st
import os
from dotenv import load_dotenv
import requests

# Load .env
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

# Page setup
st.set_page_config(page_title=" Interview Coach", page_icon="", layout="wide")
st.title(" AI Student Interview Coach")

if not GROQ_API_KEY:
    st.error(" Missing Groq API Key in .env")
    st.stop()

MODEL = "mixtral-8x7b-32768" 

if "msgs" not in st.session_state:
    st.session_state.msgs = []
if "api_count" not in st.session_state:
    st.session_state.api_count = 0

def ask_ai(prompt):
    """Call Groq API with chat prompt"""
    try:
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": MODEL,
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": 1024,
                "temperature": 0.7
            },
            timeout=30
        )
        st.session_state.api_count += 1

        if r.status_code == 200:
            return r.json()["choices"][0]["message"]["content"]
        elif r.status_code == 400:
            return " Error 400: Model issue - try switching to a free-tier model"
        elif r.status_code == 401:
            return " Error 401: Invalid API key"
        else:
            return f" Error {r.status_code}"
    except Exception as e:
        return f" Error: {str(e)[:100]}"

# Chat interface
st.subheader(" Chat with your AI Coach")

for m in st.session_state.msgs:
    st.write(f"**{m['role']}:** {m['content']}")

q = st.text_input("Ask a question:")
if st.button(" Ask"):
    if q:
        with st.spinner("Thinking..."):
            a = ask_ai(f"You are an interview coach. Answer this: {q}")
            st.session_state.msgs.append({"role": "You", "content": q})
            st.session_state.msgs.append({"role": "Coach", "content": a})
            st.experimental_rerun() 

# API Call info
st.markdown(f"API Calls this session: {st.session_state.api_count} | Groq AI | Free & Unlimited")

