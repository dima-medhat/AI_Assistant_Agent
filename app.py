import streamlit as st
import os
import sys

st.set_page_config(page_title="AI Assistant Agent", page_icon="🤖", layout="wide")

# ── Simple CSS ──
st.markdown("""
<style>
    .stApp { background: #f5f5dc; }
    [data-testid="stSidebar"] { background: #e8e4d9; }
    .stChatMessage { background: transparent !important; }
    footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.llm import create_llm
from core.memory import ChatManager
from rag_docs.loader import load_documents, split_documents
from rag_docs.store import build_vector_store
from tools.documents import set_vector_store
from agent.executor import create_agent_executor

# ── Session State ──
if "chat_manager" not in st.session_state:
    st.session_state.chat_manager = ChatManager()
if "current_chat" not in st.session_state:
    st.session_state.current_chat = st.session_state.chat_manager.create_chat()
if "api_key" not in st.session_state:
    st.session_state.api_key = ""
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "pending_message" not in st.session_state:
    st.session_state.pending_message = None

# ── Sidebar ──
with st.sidebar:
    st.title("🤖 AI Assistant Agent")
    
    st.subheader("🔑 API Key")
    api_key = st.text_input("Gemini API Key", type="password", value=st.session_state.api_key, label_visibility="collapsed")
    if api_key:
        st.session_state.api_key = api_key
        st.success("API Key Connected")
    else:
        st.warning("API Key Required")
    
    st.markdown("Get your key from [Google AI Studio](https://makersuite.google.com/app/apikey)")
    
    st.divider()
    
    st.subheader("💬 Chats")
    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.current_chat = st.session_state.chat_manager.create_chat()
        st.session_state.pending_message = None
        st.rerun()
    
    for cid, cdata in st.session_state.chat_manager.chats.items():
        icon = "▸" if cid == st.session_state.current_chat else "💬"
        if st.button(f"{icon} {cdata['title']}", key=f"chat_{cid}", use_container_width=True):
            st.session_state.current_chat = cid
            st.session_state.pending_message = None
            st.rerun()
    
    st.divider()
    
    st.subheader("📄 Documents")
    uploaded_files = st.file_uploader("Upload files", type=["pdf", "txt", "csv", "docx"], accept_multiple_files=True, label_visibility="collapsed")
    
    if uploaded_files:
        st.write(f"📎 {len(uploaded_files)} file(s) selected")
        if st.button("🚀 Process", use_container_width=True):
            if not st.session_state.api_key:
                st.error("Enter API key first!")
            else:
                with st.spinner("Processing..."):
                    try:
                        docs = load_documents(uploaded_files)
                        chunks = split_documents(docs, st.session_state.api_key)
                        vs = build_vector_store(chunks, st.session_state.api_key)
                        st.session_state.vector_store = vs
                        set_vector_store(vs)
                        st.success(f"✅ {len(docs)} docs → {len(chunks)} chunks")
                    except Exception as e:
                        st.error(f"❌ {str(e)}")
    
    st.divider()
    
    st.subheader("🧰 Quick Tools")
    cols = st.columns(2)
    with cols[0]:
        if st.button("🌤️ Weather", use_container_width=True): st.session_state.trigger_tool = "weather"; st.rerun()
        if st.button("🧮 Calc", use_container_width=True): st.session_state.trigger_tool = "calc"; st.rerun()
    with cols[1]:
        if st.button("⏰ Time", use_container_width=True): st.session_state.trigger_tool = "time"; st.rerun()
        if st.button("🔐 Pass", use_container_width=True): st.session_state.trigger_tool = "pass"; st.rerun()
    if st.button("⭐ Rate Prompt", use_container_width=True): st.session_state.trigger_tool = "rate"; st.rerun()

# ── Main Page ──
st.title("🤖 AI Assistant Agent")

chat_id = st.session_state.current_chat
chat = st.session_state.chat_manager.chats[chat_id]

# ── Display Messages ──
for msg in chat["history"].messages:
    with st.chat_message("user" if msg.type == "human" else "assistant"):
        st.write(msg.content)

if st.session_state.pending_message:
    with st.chat_message("assistant"):
        st.write("🤔 Thinking...")

# ── Handle Tool Triggers ──
if "trigger_tool" in st.session_state:
    tool = st.session_state.trigger_tool
    del st.session_state.trigger_tool
    prompts = {
        "weather": "What's the weather in Cairo?",
        "calc": "Calculate 15 * 23 + 7",
        "time": "What time is it now?",
        "pass": "Generate a strong 16-character password",
        "rate": "Rate this prompt: Explain quantum physics like I am 5 years old",
    }
    if tool in prompts:
        st.session_state.pending_message = prompts[tool]
        chat["history"].add_user_message(prompts[tool])
        st.rerun()

# ── Process Message ──
if st.session_state.pending_message:
    msg = st.session_state.pending_message
    st.session_state.pending_message = None
    
    if chat["title"] == "New Chat":
        try:
            title = st.session_state.chat_manager.generate_title(msg, st.session_state.api_key)
            st.session_state.chat_manager.set_title(chat_id, title)
        except:
            pass
    
    try:
        agent = create_agent_executor(st.session_state.api_key)
        result = agent.invoke({"messages": [("human", msg)]})
        response = result["messages"][-1].content
        
        if isinstance(response, list):
            texts = [item["text"] if isinstance(item, dict) and "text" in item else str(item) for item in response]
            response = " ".join(texts)
        
        chat["history"].add_ai_message(response)
    except Exception as e:
        chat["history"].add_ai_message(f"❌ Error: {str(e)}")
    
    st.rerun()

# ── Chat Input ──
user_input = st.chat_input("Ask me anything...")
if user_input:
    if not st.session_state.api_key:
        st.error("Please enter your Gemini API key in the sidebar!")
    else:
        st.session_state.pending_message = user_input
        chat["history"].add_user_message(user_input)
        st.rerun()