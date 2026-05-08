# 🤖 RAG Chatbot — Local AI over Your Data

A fully local RAG (Retrieval-Augmented Generation) chatbot built with Ollama, ChromaDB, and Streamlit. Ask questions about your order data or just have a general conversation — no internet or API keys required.

---

## 🧠 How It Works

```
User Question
      ↓
Check if general question (greetings, etc.)
      ↓
   RAG Search (ChromaDB + nomic-embed-text)
      ↓
Relevant context found?
      ↓              ↓
    YES               NO
      ↓               ↓
Answer from        General Chat
  your data        (qwen2.5:1.5b)
```

---

## 🗂️ Project Structure

```
Chat/
├── config.py          # All settings in one place
├── data.py            # Load JSONL and embed into ChromaDB
├── rag.py             # RAG pipeline with confidence check
├── chat.py            # Terminal chat interface
├── app.py             # Streamlit web UI
├── rag_data.jsonl     # Your data
└── chroma_db/         # Vector store (auto-created)
```

---

## ⚙️ Tech Stack

| Component | Tool |
|-----------|------|
| LLM | `qwen2.5:1.5b` via Ollama |
| Embeddings | `nomic-embed-text` via Ollama |
| Vector Store | ChromaDB |
| UI | Streamlit |
| Language | Python |

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.9+
- [Ollama](https://ollama.com) installed and running

### 2. Install Ollama Models

```bash
ollama pull qwen2.5:1.5b
ollama pull nomic-embed-text
```

### 3. Clone the Repository

```bash
git clone https://github.com/your-username/rag-chatbot.git
cd rag-chatbot
```

### 4. Install Dependencies

```bash
pip install streamlit chromadb requests
```

### 5. Add Your Data

Place your `rag_data.jsonl` file in the project root. Each line should follow this format:

```json
{"text": "Customer John from Cairo ordered 2 units of Laptop. Total amount was 1200 USD. Payment method was Credit Card and the order was Delivered.", "metadata": {"city": "Cairo", "category": "Electronics", "brand": "Dell", "payment_method": "Credit Card", "status": "Delivered"}}
```

### 6. Embed Your Data (run once)

```bash
python data.py
```

### 7. Run the App

```bash
streamlit run app.py
```

Opens at `http://localhost:8501`

---

## 💬 Usage

| Question Type | Example | Mode |
|--------------|---------|------|
| Order data | `How many orders in Austin?` | 🔍 RAG |
| Order data | `Which orders were delivered?` | 🔍 RAG |
| General chat | `How are you?` | 💬 General |
| General chat | `What is AI?` | 💬 General |

The chatbot automatically detects whether your question is about your data or a general conversation.

---

## 🔧 Configuration

All settings are in `config.py`:

```python
OLLAMA_URL       = "http://localhost:11434"
CHAT_MODEL       = "qwen2.5:1.5b"
EMBEDDING_MODEL  = "nomic-embed-text"
CHROMA_PATH      = "chroma_db"
COLLECTION_NAME  = "rag_collection"
JSONL_PATH       = "rag_data.jsonl"
BATCH_SIZE       = 10
N_RESULTS        = 3
```

### Tuning the RAG Threshold

In `rag.py`, adjust `DISTANCE_THRESHOLD` to control when RAG falls back to general chat:

```python
DISTANCE_THRESHOLD = 0.5  # lower = stricter, higher = more lenient
```

| Value | Behavior |
|-------|----------|
| `0.3` | Very strict — only very relevant docs trigger RAG |
| `0.5` | Balanced (recommended) |
| `1.0` | Loose — almost always uses RAG |

---

## 📦 Requirements

```
streamlit
chromadb
requests
```

Install all:
```bash
pip install streamlit chromadb requests
```

---

## 🔄 Re-embedding Data

If your data changes, delete the `chroma_db` folder and re-run `data.py`:

```bash
# Windows
rmdir /s /q chroma_db
python data.py

# Mac/Linux
rm -rf chroma_db
python data.py
```

---

## 📁 Data Format

Your `rag_data.jsonl` file must follow this structure (one JSON object per line):

```json
{
  "text": "Full natural language description of the record",
  "metadata": {
    "city": "Cairo",
    "category": "Electronics",
    "brand": "Dell",
    "payment_method": "Credit Card",
    "status": "Delivered"
  }
}
```

---

## 🙌 Credits

Built with:
- [Ollama](https://ollama.com) — local LLM inference
- [ChromaDB](https://www.trychroma.com) — vector database
- [Streamlit](https://streamlit.io) — web UI
