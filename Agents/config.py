import os
from dotenv import load_dotenv

load_dotenv()

# API
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# LLM
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

# Embedding model
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# Vector database path
VECTOR_DB_PATH = "vector_DB"

# Files inside vector DB
FAISS_INDEX_FILE = os.path.join(VECTOR_DB_PATH, "faiss_index.bin")
MEMORY_STORE_FILE = os.path.join(VECTOR_DB_PATH, "memory_store.pkl")

# Retrieval
TOP_K_RESULTS = 3

# Memory limit
MAX_MEMORY_BEFORE_SUMMARY = 50