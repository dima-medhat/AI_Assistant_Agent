from langchain_community.vectorstores import FAISS
from core.llm import create_embeddings


def build_vector_store(chunks, api_key):
    """Create a FAISS vector store from document chunks."""
    embeddings = create_embeddings(api_key)
    return FAISS.from_documents(documents=chunks, embedding=embeddings)