from document import final_docs
from langchain_qdrant.qdrant import QdrantVectorStore
from qdrant_collection_creation import client
from langchain_huggingface.embeddings import HuggingFaceEmbeddings

#embedding model
embed=HuggingFaceEmbeddings(model_name='ibm-granite/granite-embedding-30m-english')

vect=QdrantVectorStore(
    embedding=embed,
    client=client,
    collection_name='vect',
)

vect.add_documents(final_docs)

print("Database build successfully")