# rag.py — RAG pipeline

import requests
from data import get_collection
import chromadb
from chromadb.utils.embedding_functions import OllamaEmbeddingFunction
from config import OLLAMA_URL, EMBEDDING_MODEL, CHROMA_PATH, COLLECTION_NAME
from config import OLLAMA_URL, CHAT_MODEL, N_RESULTS



collection = get_collection()

# embedding_function = OllamaEmbeddingFunction(
#     url=f"{OLLAMA_URL}/api/embeddings",
#     model_name=EMBEDDING_MODEL
# )

# chroma_client = chromadb.PersistentClient(path=r"C:\Users\muham\Desktop\Chat\chroma_db")
# collection = chroma_client.get_collection(
#     name=COLLECTION_NAME,
#     embedding_function=embedding_function
# )

def retriever(query):
    results = collection.query(
        query_texts=[query],
        n_results=N_RESULTS
    )
    return results["documents"][0]

def llm(prompt):
    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": CHAT_MODEL,
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]

def qa(query):
    docs    = retriever(query)
    context = "\n".join(docs)

    prompt = f"""Use the following context to answer the question.
If you don't know the answer, just say you don't know.

Context:
{context}

Question: {query}

Answer:"""

    rag_response = llm(prompt)

    # Check if the RAG model indicated it doesn't know the answer
    if "i don't know" in rag_response.lower() or "i cannot answer" in rag_response.lower():
        print("\nFalling back to general chat...")
        # Fallback to general chat without specific context
        general_prompt = f"Question: {query}\n\nAnswer:"
        return llm(general_prompt)
    else:
        return rag_response

if __name__ == "__main__":
    from time import time

    def test_rag(query):
        print(f"\nQuery: {query}")
        t1     = time()
        result = qa(query)
        t2     = time()
        print(f"Inference time: {round(t2-t1, 3)} sec.")
        print(f"Result: {result}")

    test_rag("Which orders were delivered in Washington?")
    test_rag("What is the most popular payment method?")
    test_rag("How are you?")
