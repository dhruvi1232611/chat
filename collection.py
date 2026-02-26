from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams
from langchain_qdrant.qdrant import QdrantVectorStore
from document import final_docs
from langchain_huggingface.embeddings import HuggingFaceEmbeddings

#embedding model
embed=HuggingFaceEmbeddings(model_name='ibm-granite/granite-embedding-30m-english')

client = QdrantClient(path=r"D:\rag\vector_data")
collection_name = "vect"

# Recreate collection with embedding size and cosine distance
client.create_collection(
    collection_name=collection_name,
    vectors_config=VectorParams(
        size=384,       # match your embedding model
        distance="Cosine"
    )
)
vect=QdrantVectorStore(
    embedding=embed,
    client=client,
    collection_name='vect',
)

vect.add_documents(final_docs)

print("Database build successfully")


