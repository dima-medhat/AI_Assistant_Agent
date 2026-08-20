# AI Assistant Agent

An intelligent, modular AI assistant built with Python and Streamlit, powered by Google Gemini and designed to handle everyday tasks through tool calling, document-based question answering, web search, and conversational memory.

🚀 [**Live Demo**](https://ai-assistant-agent.streamlit.app/)

---

## Project Overview

**AI Assistant Agent** is a multi-purpose AI application that combines a conversational large language model with a collection of specialized tools.

The assistant can perform calculations, search the web, provide weather information, generate secure passwords, retrieve date and time information, evaluate prompts, and answer questions from uploaded documents using a Retrieval-Augmented Generation (RAG) pipeline.

The project follows a modular architecture, allowing individual tools and capabilities to be developed and maintained independently.

---

## Objectives

- Build a practical AI assistant using tool calling.
- Integrate multiple specialized tools into a single conversational agent.
- Implement Retrieval-Augmented Generation for document-based question answering.
- Support multiple document formats including PDF, TXT, CSV, and DOCX.
- Maintain conversational context through memory.
- Provide an interactive user interface using Streamlit.
- Develop a modular architecture that can be extended with additional capabilities.

---

## Technologies and Frameworks

### Core Technologies

- **Python**
- **Streamlit**
- **Google Gemini**
- **LangChain**
- **LangGraph**

### AI & RAG

- **FAISS** — vector similarity search
- **LangChain Text Splitters** — document processing and chunking
- **Gemini Embeddings** — semantic document representation
- **Retrieval-Augmented Generation (RAG)**

### Tools & Integrations

- **DuckDuckGo** — web search
- **wttr.in** — weather information
- **PyPDF** — PDF document processing
- **python-docx** — DOCX document processing

---

## Key Features

### 🤖 AI Agent

The application uses Google Gemini as the core language model. The agent can understand user requests and select the appropriate tool based on the task.

### 🧰 Tool Calling

The agent currently provides the following tools:

- 🧮 Calculator
- 🌐 Web Search
- 🌤️ Weather
- 🔐 Password Generator
- ⏰ Date & Time
- 📄 Document Search
- ⭐ Prompt Rating

### 📚 RAG Document Assistant

Users can upload documents and ask questions about their content.

Supported formats:

- PDF
- TXT
- CSV
- DOCX

The RAG pipeline processes uploaded documents, splits them into meaningful chunks, generates embeddings, stores them in a FAISS vector store, and retrieves relevant information when answering questions.

### 💬 Conversation Memory

The assistant maintains conversational context, allowing users to interact naturally across multiple messages.

### 🎯 Prompt Evaluation

The application includes a prompt-rating capability that evaluates user prompts and provides structured feedback.

---

## Installation and Setup

### 1. Clone the Repository

~~~bash
git clone https://github.com/dima-medhat/AI_Assistant_Agent.git
cd AI_Assistant_Agent
~~~

### 2. Install Dependencies

~~~bash
pip install -r requirements.txt
~~~

### 3. Gemini API Key

The application allows users to enter their Gemini API key directly through the Streamlit interface.

API keys are not stored in the repository.

---

## How to Run

Start the Streamlit application using:

~~~bash
streamlit run app.py
~~~

The application will open in your browser.

Enter your Gemini API key through the application interface and start interacting with the assistant.

---

## Project Structure

~~~text
AI_Assistant_Agent/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── agent/
│   ├── __init__.py
│   └── executor.py
│
├── core/
│   ├── __init__.py
│   ├── llm.py
│   └── memory.py
│
├── rag_docs/
│   ├── __init__.py
│   ├── loader.py
│   ├── retriever.py
│   └── store.py
│
├── tools/
│   ├── __init__.py
│   ├── calculater.py
│   ├── date_time.py
│   ├── documents.py
│   ├── password.py
│   ├── prompt.py
│   ├── search.py
│   └── weather.py
│
└── images/
    ├── Agent_Home_Page.png
    ├── Agent_Home_Page2.png
    ├── Agent_Prompt_Rate.png
    ├── Agent_RAG_Example.png
    └── Agent_password_calculator_Eample.png
~~~

---

## Screenshots

### Main Interface

![AI Assistant Home Page](images/Agent_Home_Page.png)

### Assistant Interface

![AI Assistant Home Page 2](images/Agent_Home_Page2.png)

### RAG Document Question Answering

![RAG Example](images/Agent_RAG_Example.png)

### Prompt Evaluation

![Prompt Rating](images/Agent_Prompt_Rate.png)

### Tool Usage

![Password and Calculator Example](images/Agent_password_calculator_Eample.png)

---

## Live Demo

Try the deployed application:

🚀 [**Assistant Agent**](https://ai-assistant-agent.streamlit.app/)

---

## Future Improvements

- Add more specialized tools.
- Improve long-term conversation memory.
- Expand document formats and retrieval capabilities.
- Improve agent planning and tool selection.
- Add voice interaction.

---

