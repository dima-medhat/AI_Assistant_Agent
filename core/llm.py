from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

CHAT_MODEL = "gemini-3.6-flash"
EMBEDDING_MODEL = "models/gemini-embedding-001"
TEMPERATURE = 0.2


def create_llm(api_key: str):
    """Create a Gemini chat model."""
    return ChatGoogleGenerativeAI(
        model=CHAT_MODEL,
        temperature=TEMPERATURE,
        google_api_key=api_key,
    )


def create_embeddings(api_key: str):
    """Create an embedding model (text → vectors)."""
    return GoogleGenerativeAIEmbeddings(
        model=EMBEDDING_MODEL,
        google_api_key=api_key,
    )