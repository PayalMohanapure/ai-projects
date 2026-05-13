# RAG Queue — Async RAG with Job Queue

An advanced RAG pipeline with asynchronous job processing using FastAPI, Redis Queue, and Qdrant. Queries are queued and processed by a background worker.

## What it does

- Accepts chat queries via a REST API
- Enqueues each query as a background job using Redis Queue
- Worker processes the job: searches Qdrant, generates answer with GPT
- Client polls for job result using job ID

## Architecture

```
User → POST /chat → Redis Queue → Worker (RAG + GPT) → Result
User → GET /job-status?job_id=... → Result
```

## Files

| File | Role |
|---|---|
| `server.py` | FastAPI server — accepts queries, returns job IDs |
| `client/rq_client.py` | Redis Queue connection setup |
| `queues/worker.py` | Background worker — runs RAG pipeline |
| `main.py` | Entry point — starts the FastAPI server |
| `docker-compose.yml` | Starts Valkey (Redis-compatible) service |

## Tech Stack

- Python
- FastAPI + Uvicorn
- Redis Queue (RQ)
- LangChain + Qdrant (RAG)
- OpenAI (GPT-4o-mini)
- Docker (Valkey)
- `python-dotenv`

## Setup

1. Create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

2. Start Valkey (Redis):
```bash
docker-compose up -d
```

3. Install dependencies:
```bash
pip install fastapi uvicorn rq redis langchain-openai langchain-qdrant openai python-dotenv
```

4. Start the RQ worker in a separate terminal:
```bash
rq worker
```

5. Start the API server:
```bash
python main.py
```

6. Send a query:
```bash
curl -X POST "http://localhost:8000/chat?query=What is RAG?"
```

7. Check result using the returned job_id:
```bash
curl "http://localhost:8000/job-status?job_id=your_job_id"
```
