# RAG Pipeline (Retrieval Augmented Generation)

A complete RAG system that lets you chat with your own PDF documents using semantic search and GPT.

## What it does

- Loads and chunks a PDF document into smaller pieces
- Creates vector embeddings and stores them in Qdrant
- Takes a user question, finds the most relevant chunks
- Answers the question using only content from the document
- Tells you which page number to refer to

## How it works

```
PDF → Chunks → Embeddings → Qdrant
                                ↓
User Question → Semantic Search → Relevant Chunks → GPT → Answer + Page Number
```

## Tech Stack

- Python
- LangChain (PDF loader, text splitter)
- OpenAI (text-embedding-3-large, GPT-4o-mini)
- Qdrant (vector database)
- Docker
- `python-dotenv`

## Setup

1. Create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

2. Start Qdrant:
```bash
docker-compose up -d
```

3. Install dependencies:
```bash
pip install langchain langchain-community langchain-openai langchain-qdrant langchain-text-splitters openai python-dotenv pypdf
```

4. Index your PDF first:
```bash
python index.py
```

5. Then chat with it:
```bash
python chat.py
```
