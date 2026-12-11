import os
from langchain_pinecone import PineconeVectorStore
from app.config import settings
from app.embeddings import get_embeddings

def get_vector_store():
    if not os.getenv("PINECONE_API_KEY"):
        raise RuntimeError("Set PINECONE_API_KEY in .env")
    return PineconeVectorStore(index_name=settings()["index"], embedding=get_embeddings())

def index_documents(chunks):
    if not chunks:
        raise ValueError("No document chunks to index")
    return get_vector_store().add_documents(chunks)
