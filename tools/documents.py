"""
tools/documents.py
Search uploaded documents using RAG.
"""

from langchain.tools import tool

_vector_store = None


def set_vector_store(vector_store):
    """Store vector store after document upload."""
    global _vector_store
    _vector_store = vector_store


@tool
def search_documents(query: str) -> str:
    """Search uploaded documents for information."""
    if _vector_store is None:
        return "❌ No documents uploaded yet. Please upload a file first."

    
    try:
        retriever = _vector_store.as_retriever()
        docs = retriever.invoke(query)
        if not docs:
            return "📄 No relevant information found."
        context = "\n\n".join(doc.page_content for doc in docs)
        return "📄 Relevant document content:\n\n" + context
    except Exception as e:
        return "❌ Error searching documents: " + str(e)