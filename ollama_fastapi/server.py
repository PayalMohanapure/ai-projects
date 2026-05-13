from fastapi import FastAPI, Body
from ollama import Client

app = FastAPI()

# Connect to Ollama
client = Client(host="http://localhost:11434")

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/contact-us")
def contact():
    return {"message": "Contact us via GitHub issues."}

@app.post("/chat")
def chat(message: str = Body(..., description="The message to send to the model")):
    
    response = client.chat(
        model="gemma2:2b",
        messages=[
            {
                "role": "user",
                "content": message
            }
        ]
    )

    return {
        "response": response["message"]["content"]
    }
