from qdrant_client import QdrantClient
import streamlit as st

@st.cache_resource
def get_client():
    return QdrantClient(path=r"D:\rag\vector_data")

client = get_client()
