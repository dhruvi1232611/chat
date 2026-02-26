from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams
from langchain_qdrant.qdrant import QdrantVectorStore
from document import final_docs
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
import streamlit as st

#embedding model
embed=HuggingFaceEmbeddings(model_name='ibm-granite/granite-embedding-30m-english')

client = QdrantClient(url=st.secrets["https://769fcc8e-0070-407e-b4c0-ee369c6ed19a.us-west-1-0.aws.cloud.qdrant.io"],
    api_key=st.secrets["eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.Ohg4lQMa0Z-Pnj12MEMYcFCD8ZzymQKG6fGhl1kVOpE"])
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


