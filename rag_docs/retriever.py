"""
rag/retriever.py
The RAG pipeline: retrieve relevant chunks, then ask Gemini to answer.
"""

from core.llm import create_llm


def search_and_answer(vector_store, question, api_key):
    """Find relevant chunks and generate an answer."""
    retriever = vector_store.as_retriever()
    docs = retriever.invoke(question)

    if not docs:
        return "No relevant information found in the uploaded documents."

    context = "\n\n".join(doc.page_content for doc in docs)
    llm = create_llm(api_key)

    prompt = f"""Use the following context to answer the question.

Context:
{context}

Question:
{question}
"""
    response = llm.invoke(prompt)
    return response.content