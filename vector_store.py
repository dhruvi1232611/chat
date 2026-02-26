from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from llm import model
from Prompts import prompt,parser
from langchain_qdrant.qdrant import QdrantVectorStore
from qdrant_collection_creation import client


#embedding model
embed=HuggingFaceEmbeddings(model_name='ibm-granite/granite-embedding-30m-english')

#storing vector
vect=QdrantVectorStore(
    client=client,
    collection_name='vect',
    embedding=embed
)

#vectors
ret = vect.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k":10,
        "fetch_k":20,
        "lambda_mult":0.5
    }
)

#Sequential chain
chain= prompt | model | parser