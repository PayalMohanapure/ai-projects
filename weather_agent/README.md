# Weather Agent

A ReAct-pattern AI agent that answers queries using chain-of-thought reasoning and tool calling.

## What it does

- Takes a user question via text input
- Reasons step by step: START → PLAN → TOOL → OBSERVE → OUTPUT
- Calls tools when needed (weather lookup, system commands)
- Returns a structured final answer

## Tools Available

| Tool | Description |
|---|---|
| `get_weather(city)` | Fetches current weather for any city |
| `run_command(cmd)` | Runs safe system commands (ls, pwd, whoami, date) |

## How it works

```
User: "What is the weather in Mumbai?"
  → START: understand the query
  → PLAN: need real-time data, use get_weather tool
  → TOOL: call get_weather("Mumbai")
  → OBSERVE: weather result received
  → OUTPUT: "The weather in Mumbai is 🌦 +29°C"
```

## Tech Stack

- Python
- OpenAI (GPT-4o with structured outputs)
- Pydantic (output validation)
- Requests (weather API)
- `python-dotenv`

## Setup

1. Create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

2. Install dependencies:
```bash
pip install openai pydantic requests python-dotenv
```

3. Run:
```bash
python agent.py
```
