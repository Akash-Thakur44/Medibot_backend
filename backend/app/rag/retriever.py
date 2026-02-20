"""from langchain_pinecone import PineconeVectorStore
from app.rag.doc_utils import load_embeddings

INDEX_NAME = "medical-chatbot"


def get_retriever(k: int = 3):
    embeddings = load_embeddings()

    vectorstore = PineconeVectorStore.from_existing_index(
        embedding=embeddings,
        index_name=INDEX_NAME
    )

    return vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )"""

from langchain_pinecone import PineconeVectorStore
from langchain_community.embeddings import HuggingFaceEmbeddings
from app.config import settings


def get_retriever():
    embeddings = HuggingFaceEmbeddings(
        model_name=settings.EMBEDDING_MODEL
    )

    vectorstore = PineconeVectorStore.from_existing_index(
        index_name=settings.PINECONE_INDEX_NAME,
        embedding=embeddings
    )

    return vectorstore.as_retriever(search_kwargs={"k": 4})

