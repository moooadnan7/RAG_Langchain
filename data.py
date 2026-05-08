# data.py — load JSONL and embed into ChromaDB

import json
import time
import chromadb
from chromadb.utils.embedding_functions import OllamaEmbeddingFunction
from config import (OLLAMA_URL, EMBEDDING_MODEL, CHROMA_PATH,
                    COLLECTION_NAME, JSONL_PATH, BATCH_SIZE)

def load_jsonl(filepath):
    documents = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            documents.append(json.loads(line))
    return documents

def get_collection():
    embedding_function = OllamaEmbeddingFunction(
        url=f"{OLLAMA_URL}/api/embeddings",
        model_name=EMBEDDING_MODEL
    )
    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = chroma_client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=embedding_function
    )
    return collection

def embed_documents(collection, documents):
    texts     = [doc["text"] for doc in documents]
    metadatas = [doc["metadata"] for doc in documents]
    ids       = [f"doc_{i}" for i in range(len(documents))]

    for i in range(0, len(texts), BATCH_SIZE):
        collection.add(
            documents = texts[i:i+BATCH_SIZE],
            metadatas = metadatas[i:i+BATCH_SIZE],
            ids       = ids[i:i+BATCH_SIZE]
        )
        print(f"✅ Batch {i//BATCH_SIZE + 1} — docs {i} to {i+BATCH_SIZE}")
        time.sleep(0.5)

    print("🎉 All documents embedded!")

if __name__ == "__main__":
    documents  = load_jsonl(JSONL_PATH)
    print(f"✅ Loaded {len(documents)} documents")
    collection = get_collection()
    embed_documents(collection, documents)