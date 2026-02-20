# backend/app/rag/index_builder.py

import os
from app.config import settings
from pathlib import Path
from pinecone import Pinecone, ServerlessSpec
from langchain_pinecone import PineconeVectorStore

from app.rag.doc_utils import (
    load_pdf_files,
    filter_to_minimal_docs,
    split_documents,
    load_embeddings
)



INDEX_NAME = "medical-chatbot"
DIMENSION = 384   # MiniLM embedding size


def build_index():
    # --- Pinecone client ---
    pc = Pinecone(settings.PINECONE_API_KEY)

    # --- Create index if not exists ---
    if not pc.has_index(INDEX_NAME):
        print(f"Creating Pinecone index: {INDEX_NAME}")
        pc.create_index(
            name=INDEX_NAME,
            dimension=DIMENSION,
            metric="cosine",
            spec=ServerlessSpec(
                cloud="aws",
                region="us-east-1"
            )
        )
    else:
        print(f"Index '{INDEX_NAME}' already exists")

    # --- Load documents ---
    print("Loading PDF documents...")
    docs = load_pdf_files(data_dir="data/")
    docs = filter_to_minimal_docs(docs)
    chunks = split_documents(docs)

    print(f"Total chunks: {len(chunks)}")

    # --- Embeddings ---
    embeddings = load_embeddings()

    # --- Upload to Pinecone ---
    PineconeVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        index_name=INDEX_NAME
    )

    print("✅ Pinecone index populated successfully")


if __name__ == "__main__":
    build_index()
