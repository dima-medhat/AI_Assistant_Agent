# AI Assistant Agent

An intelligent, modular AI assistant built with Python that leverages Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and a versatile tool ecosystem to answer queries, perform calculations, manage documents, and more.


[🚀 Live Demo](https://ai-assistant-agent.streamlit.app/)

---

## Table of Contents

- [Project Overview](#project-overview)
- [Objectives](#objectives)
- [Technologies and Frameworks](#technologies-and-frameworks)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [How to Run](#how-to-run)
- [Screenshots](#screenshots)
- [Future Improvements](#future-improvements)
- [License](#license)

---

## Project Overview

The **AI Assistant Agent** is a Python-based conversational AI system designed to function as a multi-purpose digital assistant. It integrates a core LLM engine with specialized tools (calculator, weather, search, password generation, document handling, etc.) and a RAG pipeline for context-aware responses based on uploaded documents.

The architecture follows a clean separation of concerns:

- **Core**: Handles LLM interactions and memory management.
- **Agent / Executor**: Orchestrates tool selection and execution.
- **Tools**: Modular plugins for specific tasks.
- **RAG Docs**: Document ingestion, vector storage, and retrieval for knowledge-grounded answers.

---

## Objectives

- Build a modular AI assistant capable of handling diverse user tasks through specialized tools.
- Integrate a Retrieval-Augmented Generation (RAG) system to provide accurate, document-grounded responses.
- Implement persistent memory to maintain context across conversations.
- Create an extensible architecture where new tools can be added with minimal friction.
- Deliver a user-friendly interface with clear visual feedback and examples.

---

## Technologies and Frameworks

| Category               | Technology                                        |
| ---------------------- | ------------------------------------------------- |
| **Language**           | Python 3.x                                        |
| **Environment**        | Virtual Environment (`.venv`)                     |
| **LLM / AI**           | OpenAI API / Compatible LLM providers             |
| **RAG & Vector Store** | LangChain / LlamaIndex (or custom implementation) |
| **Embeddings**         | OpenAI Embeddings or local embedding models       |
| **Web Framework**      | Streamlit / Flask / FastAPI                       |
| **Configuration**      | `python-dotenv` for environment variables         |
| **Version Control**    | Git                                               |

&gt; **Note:** Specific package versions are listed in `requirements.txt`.

---

## Project Structure

```
AI_Assistant_Agent/
│
├── .venv/                          # Python virtual environment
├── .env                            # Environment variables (API keys, configs)
├── .gitignore                      # Git ignore rules
├── app.py                          # Main application entry point
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
│
├── agent/                          # Agent orchestration layer
│   ├── __init__.py
│   └── executor.py                 # Tool execution and routing logic
│
├── core/                           # Core AI engine
│   ├── __init__.py
│   ├── llm.py                      # LLM client and interaction logic
│   └── memory.py                   # Conversation memory management
│
├── images/                         # Application screenshots and assets
│   ├── Agent_Home_Page.png
│   ├── Agent_Home_Page2.png
│   ├── Agent_password_calculator_Example.png
│   ├── Agent_Prompt_Rate.png
│   └── Agent_RAG_Example.png
│
├── rag_docs/                       # RAG pipeline components
│   ├── __init__.py
│   ├── loader.py                   # Document loading and parsing
│   ├── retriever.py                # Document retrieval logic
│   └── store.py                    # Vector store management
│
└── tools/                          # Assistant tools / skills
    ├── __init__.py
    ├── calculater.py               # Calculator tool
    ├── date_time.py                # Date and time utilities
    ├── documents.py                # Document processing tool
    ├── password.py                 # Password generator tool
    ├── prompt.py                   # Prompt evaluation / rating tool
    ├── search.py                   # Web search tool
    └── weather.py                  # Weather information tool
```

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone &lt;repository-url&gt;
cd AI_Assistant_Agent
```

### 2. Create and Activate Virtual Environment

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory and add your API keys and configuration:

```env
# Example .env file
OPENAI_API_KEY=your_openai_api_key_here
# Add other required environment variables as needed
```

&gt; **Important:** Never commit your `.env` file to version control. It is already included in `.gitignore`.

---

## How to Run

### Start the Application

With the virtual environment activated, run:

```bash
python app.py
```

If the project uses a web framework (e.g., Streamlit), the command may be:

```bash
streamlit run app.py
```

or

```bash
flask run
```

Refer to the framework-specific configuration in `app.py` for the exact command.

### Access the Interface

Once running, open your browser and navigate to the local address displayed in the terminal (e.g., `http://localhost:5000` or `http://localhost:8501`).

---

## Screenshots

Below are screenshots showcasing the AI Assistant Agent in action:

| Screenshot                              | Description                                 |
| --------------------------------------- | ------------------------------------------- |
| `Agent_Home_Page.png`                   | Main landing page of the assistant          |
| `Agent_Home_Page2.png`                  | Extended home page view                     |
| `Agent_password_calculator_Example.png` | Password generator and calculator tool demo |
| `Agent_Prompt_Rate.png`                 | Prompt evaluation and rating feature        |
| `Agent_RAG_Example.png`                 | Retrieval-Augmented Generation in action    |

---

## Future Improvements

- **Voice Interaction:** Add voice input and text-to-speech output for hands-free interaction.
- **User Authentication:** Add login/session management and persistent conversation history per user.
- **Expanded Tool Library:** Integrate calendar scheduling, email drafting, and secure code execution tools.
- **Feedback Loop:** Allow users to rate responses, enabling continuous model improvement over time.

---
