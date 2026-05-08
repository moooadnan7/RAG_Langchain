# chat.py — interactive chat with memory
import requests
from rag import qa
from config import OLLAMA_URL, CHAT_MODEL

conversation_history = []

def chat_with_rag(user_input):
    """RAG-powered chat — always searches order data first"""
    return qa(user_input)

def chat_simple(user_input):
    """Simple chat without RAG — general conversation"""
    conversation_history.append({
        "role": "user",
        "content": user_input
    })

    response = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json={
            "model": CHAT_MODEL,
            "messages": conversation_history,
            "stream": False
        }
    )

    reply = response.json()["message"]["content"]
    conversation_history.append({
        "role": "assistant",
        "content": reply
    })
    return reply

def run_chat():
    print(f"🤖 RAG Chatbot — type 'exit' to quit")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Goodbye! 👋")
            break

        # General chat mode — only if user types 'chat:'
        if user_input.lower().startswith("chat:"):
            query = user_input[5:].strip()
            print("\n💬 General chat...\n")
            response = chat_simple(query)

        # RAG mode — DEFAULT for everything else
        else:
            response = chat_with_rag(user_input)

        print(f"\n🤖 Assistant: {response}\n")

if __name__ == "__main__":
    run_chat()