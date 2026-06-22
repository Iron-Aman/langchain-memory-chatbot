# LangChain Memory Chatbot

A conversational AI chatbot built using **LangChain**, **Groq**, and **Streamlit** with conversation memory support.

## Features

- LangChain LCEL Chains
- Groq LLM Integration
- Streamlit Chat Interface
- Conversation Memory
- Chat History Persistence (Session State)
- Prompt Templates
- Output Parsers
- ChatGPT-style UI

## Tech Stack

- Python
- LangChain
- Groq
- Streamlit
- python-dotenv

## Project Structure

```text
langchain-memory-chatbot/
│
├── app.py
├── streamlit_app.py
├── README.md
├── pyproject.toml
├── uv.lock
├── screenshots/
│   ├── home_page.png
│   ├── chat_example.png
│   └── chat_example_continued.png
└── .gitignore
```

## Installation

```bash
git clone https://github.com/Iron-Aman/langchain-memory-chatbot.git

cd langchain-memory-chatbot

uv sync
```

## Run the Application

```bash
streamlit run streamlit_app.py
```

## Screenshots

### Home Page

![Home Page](screenshots/home_page.png)

### Chat Example

![Chat Example](screenshots/chat_example.png)

### Continued Conversation

![Continued Conversation](screenshots/chat_example_continued.png)

## Architecture

```text
User
 ↓
Streamlit Chat UI
 ↓
Session State Memory
 ↓
get_response()
 ↓
Prompt Template + Chat History
 ↓
Groq LLM
 ↓
Response
```

## Future Improvements

- Long-Term Memory Storage
- RAG Integration
- Multi-Agent Workflows

## Learning Outcomes

This project demonstrates:

- LangChain Fundamentals
- LCEL Chains
- Prompt Templates
- Output Parsers
- HumanMessage and AIMessage
- MessagesPlaceholder
- Conversation Memory Management
- Streamlit Session State
- Groq API Integration
- Streamlit Frontend Development
- Basic AI Application Architecture