# Ollama FastAPI Server

A REST API that wraps a locally running Ollama LLM and exposes it as a clean HTTP endpoint.

## What it does

- Exposes a `POST /chat` endpoint that accepts a message and returns an LLM response
- Connects to a locally running Ollama server (Gemma 2B model)
- Demonstrates how to serve a local open-source LLM via a REST API

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| GET | `/contact-us` | Contact info |
| POST | `/chat` | Send a message, get a response |

## Tech Stack

- Python
- FastAPI
- Ollama
- Uvicorn

## Setup

1. Install and start Ollama:
```bash
# Download from https://ollama.com
ollama pull gemma2:2b
ollama serve
```

2. Install dependencies:
```bash
pip install fastapi ollama uvicorn
```

3. Run the server:
```bash
uvicorn server:app --reload
```

4. Test:
```bash
curl -X POST "http://localhost:8000/chat" -H "Content-Type: application/json" -d '"What is AI?"'
```
