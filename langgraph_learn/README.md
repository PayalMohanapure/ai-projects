# LangGraph Chatbots

LangGraph-based chatbots demonstrating stateful graphs, conditional routing, and persistent conversation memory.

## Files

### `chat2.py` — Conditional Routing Graph
- Builds a LangGraph state machine with two paths
- Evaluates the LLM response — if too short, routes to a second node to elaborate
- Demonstrates conditional edges and multi-node graph design

### `chat_checkpoint.py` — MongoDB Persistent Chatbot
- Full chatbot with conversation history saved to MongoDB
- Uses LangGraph's `MongoDBSaver` checkpointer
- Supports multiple conversation threads via thread ID
- Conversation persists across sessions

## Tech Stack

- Python
- LangGraph
- LangChain (OpenAI integration)
- MongoDB (for checkpointing)
- `python-dotenv`

## Setup

1. Create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

2. Install dependencies:
```bash
pip install langgraph langchain-openai langchain-core pymongo python-dotenv
```

3. For `chat_checkpoint.py` — start MongoDB:
```bash
# Using Docker
docker run -d -p 27017:27017 mongo
```

4. Run:
```bash
python chat2.py
python chat_checkpoint.py
```
