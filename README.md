# AI Projects

A collection of AI/ML projects built with Python, OpenAI, LangChain, LangGraph, and more.

## Projects

| Project | Description | Tech Stack |
|---|---|---|
| [langgraph_learn](./langgraph_learn/) | LangGraph chatbots with conditional routing and MongoDB persistence | LangGraph, LangChain, MongoDB |
| [mem_agent](./mem_agent/) | Memory-augmented chatbot with persistent vector memory | Mem0, Qdrant, OpenAI, Docker |
| [ollama_fastapi](./ollama_fastapi/) | REST API wrapper for local LLM using Ollama | FastAPI, Ollama |
| [rag](./rag/) | RAG pipeline — index PDFs and answer questions from them | LangChain, Qdrant, OpenAI, Docker |
| [rag_queue](./rag_queue/) | Async RAG pipeline with job queue architecture | FastAPI, Redis Queue, Qdrant, Docker |
| [voice_agent](./voice_agent/) | Voice assistant and agentic voice AI with tool calling | OpenAI, SpeechRecognition, AsyncIO |
| [weather_agent](./weather_agent/) | ReAct-pattern AI agent with weather and command tools | OpenAI, Pydantic, Requests |

## Skills Demonstrated

- **Agentic AI** — ReAct pattern, chain-of-thought reasoning, tool calling, structured outputs
- **RAG** — Document loading, chunking, vector embeddings, semantic search
- **LangGraph** — Stateful graphs, conditional routing, MongoDB checkpointing
- **Voice AI** — Speech-to-text, text-to-speech, real-time audio pipeline
- **Backend** — FastAPI REST APIs, Redis job queues, async Python
- **Infrastructure** — Docker, Qdrant vector DB, MongoDB, Redis

## Setup

Each project has its own README with setup instructions. All projects require a `.env` file — copy the `.env.example` in each folder and fill in your API keys.

```bash
pip install -r requirements.txt
```
