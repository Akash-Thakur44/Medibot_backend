# backend/app/config.py

import os

class Settings:
    # API Keys (READ BY NAME, NOT VALUE)
    PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")

    # Pinecone
    PINECONE_INDEX_NAME = "medical-chatbot"
    PINECONE_DIMENSION = 384
    PINECONE_METRIC = "cosine"

    # Embeddings
    EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

    # Chunking
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 20


settings = Settings()

