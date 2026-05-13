# Voice Agent

Two voice AI projects — a simple voice assistant and an advanced agentic voice AI with tool calling.

## Files

### `chain.py` — Voice Assistant
A full voice conversation loop:
- Listens to microphone input
- Converts speech to text (Google STT)
- Sends to GPT for a response
- Speaks the reply back using OpenAI TTS
- Maintains full conversation history

### `voice_agent.py` — Agentic Voice AI
An advanced voice agent with chain-of-thought reasoning and tool use:
- Voice input via microphone
- ReAct reasoning loop (START → PLAN → TOOL → OBSERVE → OUTPUT)
- Can call tools: `get_weather(city)` and `run_command(cmd)`
- Speaks the final answer back using OpenAI TTS
- Uses Pydantic structured outputs for reliable JSON parsing

## Tech Stack

- Python
- OpenAI (GPT-4.1-mini, TTS `gpt-4o-mini-tts`)
- SpeechRecognition (Google STT)
- AsyncIO (streaming audio playback)
- Pydantic (structured outputs)
- `python-dotenv`

## Setup

1. Create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the simple voice assistant:
```bash
python chain.py
```

4. Run the agentic voice AI:
```bash
python voice_agent.py
```

> Make sure your microphone is connected and working before running.
