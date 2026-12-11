from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents, chunk_size=900, chunk_overlap=150):
    if chunk_size <= 0 or not 0 <= chunk_overlap < chunk_size:
        raise ValueError("Require chunk_size > chunk_overlap >= 0")
    return RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap).split_documents(documents)
