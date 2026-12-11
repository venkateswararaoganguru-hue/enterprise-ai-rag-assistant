from app.config import settings
from app.vector_store import index_documents
from ingestion.document_loader import load_documents
from ingestion.text_splitter import split_documents

def main():
    docs = load_documents(settings()["data_dir"])
    if not docs:
        raise SystemExit("No .txt, .md or .pdf documents found")
    chunks = split_documents(docs)
    ids = index_documents(chunks)
    print(f"Indexed {len(ids)} chunks from {len(docs)} documents")

if __name__ == "__main__":
    main()
