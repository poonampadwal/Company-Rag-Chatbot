# Company Document Chatbot using RAG

This project is a simple RAG chatbot using FastAPI, ChromaDB, Ollama, and a simple HTML frontend.

## Features

- Upload PDF, Word, Excel, CSV, TXT files
- Extract text from documents
- Split text into chunks
- Create embeddings using Ollama `nomic-embed-text`
- Store vectors in ChromaDB
- Ask questions using RAG
- Answer using local LLM such as `mistral`
- Show sources
- Simple frontend
- Docker support

## Tech Stack

- Python
- FastAPI
- ChromaDB
- LangChain text splitter
- Ollama
- Mistral model
- Nomic embedding model
- HTML/CSS/JavaScript frontend
- Docker

## Prerequisites

Install Python 3.11 or above.

Install Ollama from https://ollama.com

Pull models:

```bash
ollama pull mistral
ollama pull nomic-embed-text
```

Make sure Ollama is running:

```bash
ollama serve
```

Usually Ollama runs at:

```text
http://localhost:11434
```

## Run without Docker

Go to backend folder:

```bash
cd company-rag-chatbot/backend
```

Create virtual environment:

```bash
python -m venv venv
```

Activate on Windows Git Bash:

```bash
source venv/Scripts/activate
```

Activate on Windows CMD:

```cmd
venv\Scripts\activate
```

Install requirements:

```bash
pip install -r requirements.txt
```

Copy env file:

```bash
cp .env.example .env
```

Run backend:

```bash
uvicorn app.main:app --reload
```

Open API docs:

```text
http://127.0.0.1:8000/docs
```

Open frontend:

```text
company-rag-chatbot/frontend/index.html
```

You can open it directly in browser.

## Run with Docker

Make sure Ollama is installed and running on your host machine.

From project root:

```bash
docker compose up --build
```

Backend will run at:

```text
http://127.0.0.1:8000
```

Open frontend file directly:

```text
frontend/index.html
```

## API Endpoints

| Method | URL | Purpose |
|---|---|---|
| GET | `/` | API home |
| GET | `/health` | Health check |
| POST | `/api/upload` | Upload and index document |
| POST | `/api/chat` | Ask question |
| GET | `/api/documents` | List indexed documents |
| DELETE | `/api/documents/{document_id}` | Delete indexed document chunks |

## Common Issues

### Issue: Ollama connection failed

Check Ollama is running:

```bash
ollama serve
```

Check models:

```bash
ollama list
```

### Issue: Model not found

Run:

```bash
ollama pull mistral
ollama pull nomic-embed-text
```

### Issue: Frontend cannot connect

Make sure backend is running at:

```text
http://127.0.0.1:8000
```

## Interview Explanation

This project uses RAG, which means Retrieval-Augmented Generation. Uploaded documents are converted into chunks and embeddings. These embeddings are stored in ChromaDB. When the user asks a question, the system searches the most relevant chunks and sends them as context to the LLM through Ollama. The LLM answers based only on the retrieved document context.
