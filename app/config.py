import os
from dotenv import load_dotenv
load_dotenv()

def settings():
    return {
        "index": os.getenv("PINECONE_INDEX_NAME", "enterprise-knowledge"),
        "llm": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        "embedding": os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"),
        "data_dir": os.getenv("DATA_DIR", "data/sample_documents"),
    }
