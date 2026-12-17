"""Manual Pinecone retrieval check. Requires Pinecone credentials; not a unit test."""
from app.vector_store import get_vector_store

# Connect to Pinecone
vector_store = get_vector_store()

# Employee question
question = "How do employees request application access?"

# Search relevant documents
results = vector_store.similarity_search(
    question,
    k=2
)

# Display retrieved documents
for i, doc in enumerate(results, start=1):

    print(f"\nDocument {i}")

    print("Content:", doc.page_content)

    print("Source:", doc.metadata.get("source"))