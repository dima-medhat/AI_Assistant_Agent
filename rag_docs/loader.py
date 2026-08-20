import os
import tempfile
from langchain_community.document_loaders import (
    CSVLoader, Docx2txtLoader, PyPDFLoader, TextLoader
)
from langchain_experimental.text_splitter import SemanticChunker
from core.llm import create_embeddings

BREAKPOINT_THRESHOLD = "percentile"


def load_documents(uploaded_files):
    """Read uploaded files and return LangChain Document objects."""
    documents = []

    for file in uploaded_files:
        suffix = os.path.splitext(file.name)[1].lower()

        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(file.getvalue())
            file_path = tmp.name

        try:
            loader = _get_loader(file_path, suffix)
            if loader:
                documents.extend(loader.load())
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    return documents


def _get_loader(path, suffix):
    """Pick the right loader for the file type."""
    loaders = {
        ".pdf": PyPDFLoader,
        ".txt": TextLoader,
        ".csv": CSVLoader,
        ".docx": Docx2txtLoader,
    }
    loader_class = loaders.get(suffix)
    return loader_class(path) if loader_class else None


def split_documents(documents, api_key):
    """Split documents into semantic chunks using embeddings."""
    if not documents:
        return []

    embeddings = create_embeddings(api_key)
    splitter = SemanticChunker(
        embeddings,
        breakpoint_threshold_type=BREAKPOINT_THRESHOLD
    )
    return splitter.split_documents(documents)