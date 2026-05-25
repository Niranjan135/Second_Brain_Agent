import os
import pickle
import faiss
import numpy as np

from Agents.embedding_model import get_embedding
from Agents.config import (
    VECTOR_DB_PATH,
    FAISS_INDEX_FILE,
    MEMORY_STORE_FILE,
    TOP_K_RESULTS
)

# Create folder if not exists
os.makedirs(VECTOR_DB_PATH, exist_ok=True)

dimension = 384

# Load or create FAISS index
if os.path.exists(FAISS_INDEX_FILE):
    index = faiss.read_index(FAISS_INDEX_FILE)
else:
    index = faiss.IndexFlatL2(dimension)

# Load memory store
if os.path.exists(MEMORY_STORE_FILE):
    with open(MEMORY_STORE_FILE, "rb") as f:
        memory_store = pickle.load(f)
else:
    memory_store = []


def save_db():
    faiss.write_index(index, FAISS_INDEX_FILE)
    with open(MEMORY_STORE_FILE, "wb") as f:
        pickle.dump(memory_store, f)


def store_memory(text):

    embedding = get_embedding(text)
    embedding = np.array([embedding]).astype("float32")

    index.add(embedding)

    memory_store.append(text)

    save_db()


def retrieve_memories(query):

    if len(memory_store) == 0:
        return []

    query_embedding = get_embedding(query)
    query_embedding = np.array([query_embedding]).astype("float32")

    distances, indices = index.search(query_embedding, TOP_K_RESULTS)

    results = []

    for idx in indices[0]:
        if idx < len(memory_store):
            results.append(memory_store[idx])

    return results