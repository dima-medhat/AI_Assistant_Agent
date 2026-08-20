"""
core/memory.py
Manages chat conversations — creating sessions, storing history, generating titles.
"""

import uuid
from langchain_core.chat_history import InMemoryChatMessageHistory
from core.llm import create_llm


class ChatManager:
    """Handles all chat sessions in memory."""

    def __init__(self):
        self.chats = {}  # chat_id -> {title, history}

    def create_chat(self) -> str:
        """Create a new empty chat session."""
        chat_id = str(uuid.uuid4())
        self.chats[chat_id] = {
            "title": "New Chat",
            "history": InMemoryChatMessageHistory()
        }
        return chat_id

    def get_history(self, chat_id: str):
        """Get the message history for a chat."""
        return self.chats[chat_id]["history"]

    def set_title(self, chat_id: str, title: str):
        """Rename a chat."""
        self.chats[chat_id]["title"] = title

    def generate_title(self, user_message: str, api_key: str) -> str:
        """Use AI to create a short title from the first message."""
        llm = create_llm(api_key)
        prompt = f"""Generate a short title (max 5 words, no quotes, no period) for:
{user_message}"""
        response = llm.invoke(prompt)
        
        # Handle both old string format and new list format
        content = response.content
        if isinstance(content, list):
            texts = []
            for item in content:
                if isinstance(item, dict) and "text" in item:
                    texts.append(item["text"])
                elif isinstance(item, str):
                    texts.append(item)
            content = " ".join(texts) if texts else "New Chat"
        
        return content.strip() if content else "New Chat"