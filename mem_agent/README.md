# Memory Agent

A chatbot with long-term persistent memory using Mem0 and Qdrant vector database. The bot remembers facts about the user across conversations.

## What it does

- Searches vector memory for relevant past information before every reply
- Generates responses using stored user context
- Stores each conversation turn back into memory
- Memory persists across sessions using Qdrant vector database

## How it works

```
User input
    → Search Qdrant memory for relevant facts
    → Build system prompt with retrieved memories
    → Generate response with GPT
    → Store conversation back to memory
```

## Tech Stack

- Python
- Mem0 AI
- Qdrant (vector database)
- OpenAI (embeddings + chat)
- Docker
- `python-dotenv`

## Setup

1. Create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

2. Start Qdrant using Docker:
```bash
docker-compose up -d
```

3. Install dependencies:
```bash
pip install mem0ai openai python-dotenv
```

4. Run:
```bash
python memory.py
```
