from dotenv import load_dotenv
from openai import OpenAI

import os
import json

load_dotenv()

client = OpenAI()

print("\n\n\n")

message_history = [{
    "role": "system",
    "content": (
        "You are a math tutor. "
        "You MUST explain the solution step-by-step. "
        "ALWAYS respond ONLY in valid JSON format. "
        "The JSON must contain two keys: "
        "'step' and 'content'. "
        "Valid step values are: START, PLAN, OUTPUT."
    )
}]

user_query = input("Input your query: ")
message_history.append({
    "role": "user",
    "content": f"Solve the following mathematical expression. "
               f"Explain each step clearly and respond in JSON.\n"
               f"Expression: {user_query}"
})

while True:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type": "json_object"},
        messages=message_history
    )
    raw_result = response.choices[0].message.content
    message_history.append({"role": "assistant", "content": raw_result})
    parsed_result = json.loads(raw_result)

    print(parsed_result.get("content"))

    if parsed_result.get("step") == "OUTPUT":
        break
