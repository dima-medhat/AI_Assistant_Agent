from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent

from tools.calculater import calculate
from tools.search import web_search
from tools.weather import get_weather
from tools.password import generate_password
from tools.date_time import get_current_time
from tools.documents import search_documents
from tools.prompt import rate_prompt

CHAT_MODEL = "gemini-3.6-flash"
TEMPERATURE = 0.2

ALL_TOOLS = [
    calculate,
    web_search,
    get_weather,
    generate_password,
    get_current_time,
    search_documents,
    rate_prompt,
]

SYSTEM_PROMPT = """You are a helpful AI assistant with access to tools.

Available Tools:
1. calculate — Math calculations (e.g., "15 * 3", "sqrt(16)")
2. web_search — Current info and news
3. get_weather — Weather for a city (no API key needed)
4. generate_password — Create secure passwords
5. get_current_time — Current time and date
6. search_documents — Search uploaded PDFs/TXTs
7. rate_prompt — Analyze and rate prompts with CTCO feedback

Instructions:
- Use the right tool when needed.
- Answer directly when no tool is needed.
- Be concise and helpful."""


def create_agent_executor(api_key: str):
    """Create the AI agent with all tools."""
    
    llm = ChatGoogleGenerativeAI(
        model=CHAT_MODEL,
        temperature=TEMPERATURE,
        google_api_key=api_key,
    )
    
    agent = create_react_agent(
        model=llm,
        tools=ALL_TOOLS,
        prompt=SYSTEM_PROMPT,
    )
    
    return agent