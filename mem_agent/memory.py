from mem0 import Memory
import os
from dotenv import load_dotenv
import json
from openai import OpenAI

# Load env
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_API_KEY)

# mem0 config
config = {
    "version": "v1.1",
    "embedder": {
        "provider": "openai",
        "config": {
            "api_key": OPENAI_API_KEY,
            "model": "text-embedding-3-small"
        }
    },
    "llm": {
        "provider": "openai",
        "config": {
            "api_key": OPENAI_API_KEY,
            "model": "gpt-4.1"
        }
    },
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "host": "localhost",
            "port": 6333
        }
    }
}

mem_client = Memory.from_config(config)

USER_ID = "payal"

while True:
    user_query = input("> ")

    # 1️⃣ Search memory (FIXED)
    search_memory = mem_client.search(
        query=user_query,
        user_id=USER_ID
    )

    # 2️⃣ Format memory safely
    memories = [
        {
            "id": mem.get("id"),
            "memory": mem.get("memory")
        }
        for mem in search_memory.get("results")
    ]

    print("\nFound memories:", memories)

    SYSTEM_PROMPT = f"""
You know the following about the user:
{json.dumps(memories, indent=2)}
"""

    # 3️⃣ Correct OpenAI call (FIXED)
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_query}
        ]
    )

    ai_response = response.choices[0].message.content
    print("AI:", ai_response)

    # 4️⃣ Store conversation in memory
    mem_client.add(
        user_id=USER_ID,
        messages=[
            {"role": "user", "content": user_query},
            {"role": "assistant", "content": ai_response}
        ]
    )

    print("Conversation stored in memory.\n")
