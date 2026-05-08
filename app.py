# app.py — Streamlit UI for RAG Chatbot
import streamlit as st
import requests
from rag import qa
from config import OLLAMA_URL, CHAT_MODEL

# ── Page Config ───────────────────────────────────────────────────
st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="🤖",
    layout="centered"
)
st.title("🤖 RAG Chatbot")
st.caption("Ask anything about your order data")

# ── Session State ─────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "history" not in st.session_state:
    st.session_state.history = []

# ── Chat Functions ────────────────────────────────────────────────
def chat_simple(user_input):
    st.session_state.history.append({
        "role": "user",
        "content": user_input
    })
    response = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json={
            "model": CHAT_MODEL,
            "messages": st.session_state.history,
            "stream": False
        }
    )
    reply = response.json()["message"]["content"]
    st.session_state.history.append({
        "role": "assistant",
        "content": reply
    })
    return reply

# ── Smart Response — RAG first, fallback to chat ──────────────────
def smart_response(user_input):
    # Step 1 — try RAG first
    rag_answer = qa(user_input)

    # Step 2 — if RAG found nothing → fallback to general chat
    if rag_answer is None:
        return chat_simple(user_input), "💬 General"

    return rag_answer, "🔍 Data"

# ── Display Chat History ──────────────────────────────────────────
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "source" in message:
            st.caption(f"Source: {message['source']}")

# ── Chat Input ────────────────────────────────────────────────────
if prompt := st.chat_input("Ask about your orders..."):

    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response, source = smart_response(prompt)
        st.markdown(response)
        st.caption(f"Source: {source}")

    # Save assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "source": source
    })

# ── Sidebar ───────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")
    st.write(f"**Model:** `{CHAT_MODEL}`")
    st.write(f"**Ollama:** `{OLLAMA_URL}`")

    st.divider()

    st.header("🔍 How it Works")
    st.write("1️⃣ Searches your order data first")
    st.write("2️⃣ If not found → general chat")

    st.divider()

    st.header("💡 Example Questions")
    st.code("How many orders in Austin?")
    st.code("Which orders were delivered?")
    st.code("How are you?")

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.session_state.history = []
        st.rerun()