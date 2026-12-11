from pathlib import Path
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader

def load_documents(folder):
    docs = []
    for path in sorted(Path(folder).rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() == ".pdf":
            docs.extend(PyPDFLoader(str(path)).load())
        elif path.suffix.lower() in (".txt", ".md"):
            docs.append(Document(page_content=path.read_text(encoding="utf-8"), metadata={"source": str(path)}))
    return docs
