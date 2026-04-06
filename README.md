# 🌾 Personal PDF Chatbot

A fully local, privacy-focused Retrieval-Augmented Generation (RAG) application that allows you to chat with your PDF documents. 

This chatbot uses open-source Large Language Models (LLMs) running locally on your machine via **Ollama**, ensuring none of your private documents are sent to the cloud.

## Features
- **100% Local & Private:** Processes documents and generates answers entirely on your machine.
- **Context-Aware:** Powered by LangChain, the bot understands the context of your PDFs when answering queries.
- **Accurate Embeddings:** Uses `nomic-embed-text` for high-quality document retrieval.
- **Smart Generation:** Leverages Microsoft's `phi3` model for quick, smart, and lightweight answers.

## Tech Stack
- **Dependencies & Environment:** `uv`
- **Orchestration:** [LangChain](https://python.langchain.com/)
- **Local LLM & Embeddings:** [Ollama](https://ollama.ai/)
- **Vector Database:** [Chroma](https://www.trychroma.com/)

## Prerequisites
Before you begin, ensure you have the following installed:
1. **Python 3.10+**
2. **[uv](https://github.com/astral-sh/uv)** (Python package manager)
3. **[Ollama](https://ollama.com/download)** installed and running.

You must download the necessary local models through Ollama before running the bot:
```bash
ollama pull phi3
ollama pull nomic-embed-text
```

## Installation

1. Clone this repository (or download the files):
```bash
git clone https://github.com/YourUsername/Personal-PDF-Chatbot.git
cd "Personal PDF Chatbot"
```

2. Sync and install the dependencies using `uv`:
```bash
uv sync
```

## Usage
*Note: Make sure your PDFs are ingested into your `data/vector_store` using your ingestion script before chatting!*

Run the main application:
```bash
python main.py
```

The chatbot will start in your terminal, and you can begin asking questions about your documents! Type `exit` or `quit` to stop the program.
