from functools import lru_cache
import langchain_huggingface
from app.config import settings

@lru_cache(maxsize=1)
def get_embeddings():
    return langchain_huggingface.HuggingFaceEmbeddings(model_name=settings()["embedding"])
