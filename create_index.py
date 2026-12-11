from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

load_dotenv()

pc = Pinecone()

index_name = "enterprise-rag-vectors"

if not pc.has_index(index_name):

    pc.create_index(
        name=index_name,
        vector_type="dense",
        dimension=384,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )

    print("Pinecone index created successfully!")

else:
    print("Index already exists!")

index = pc.describe_index(index_name)

print("Index Name:", index.name)
print("Dimensions:", index.dimension)
print("Metric:", index.metric)