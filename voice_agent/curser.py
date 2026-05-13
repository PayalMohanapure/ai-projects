from dotenv import load_dotenv
from openai import OpenAI, AsyncOpenAI
from openai.helpers import LocalAudioPlayer
import requests
import subprocess
from pydantic import BaseModel, Field
from typing import Optional
import json
import asyncio
import speech_recognition as sr

load_dotenv()

client = OpenAI()
async_client = AsyncOpenAI()



async def tts(speech: str):
    async with async_client.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",
        voice="coral",
        input=speech,
        response_format="pcm",
    ) as response:
        await LocalAudioPlayer().play(response)


ALLOWED_COMMANDS = {"ls", "pwd", "whoami", "date", "echo", "cat"}

def get_command(cmd: str):
    parts = cmd.strip().split()
    if not parts or parts[0] not in ALLOWED_COMMANDS:
        return f"Command '{parts[0] if parts else ''}' is not allowed."
    result = subprocess.run(parts, capture_output=True, text=True, timeout=10)
    return result.stdout or result.stderr





def get_weather(city:str):
    url = f"https://wttr.in/{city.lower()}?format=%c+%t"
    response = requests.get(url, timeout=10)



    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"
    
    else:
        return "Sorry, I couldn't fetch the weather information right now."  
    
available_tools = {
    "get_weather": get_weather, 
    "run_command": get_command
    

} 


SYSTEM_PROMPT = """
you are an expert AI assistant in resolving user queries using chain of thought
you work on start plan and output steps. You need to first plan what need to be
done.The plan can be multiple steps. Once you think in a plan has done finally you
you can give output.You can also call a tool if required from the list of available tools.
for every tool call you need to wait the output of the tool before proceeding to the next step in the plan.

Rules:
-strictly follow the given JSON output format
-Only Run one step at a time
-The sequence of step its Start (where user gives an input) Plan (that can be multiple time)


Output JSON format:
{"step": "START" | "PLAN" | "TOOL" | "OBSERVE" | "OUTPUT" ,"content": "string","tool": "string","input": "string"}

Available Tools:
-get_weather(city:str): Take the city name as an input and return the current weather information for that city.
-run_command(cmd:str): Take a linux command as input and execute it on the user system , returning the command's output.

Example 1:
User: What is the weather in Delhi?

Assistant:
{"step":"START","content":"User is asking for the current weather in Delhi"}

{"step":"PLAN","content":"I need to determine if this request requires external data"}

{"step":"PLAN","content":"Weather is real-time information, so I must call a tool"}

{"step":"PLAN","content":"The correct tool to use is get_weather with city Delhi"}

{"step":"TOOL","tool":"get_weather","input":"Delhi","content":"Calling weather tool"}


{"step":"OBSERVE","content":"Tool returned: The weather in Delhi is 🌤 +34°C"}

{"step":"OUTPUT","content":"The weather in Delhi is 🌤 +34°C"}



Example 2:
User: Tell me the weather in Mumbai

Assistant:
{"step":"START","content":"User wants to know the weather for Mumbai"}

{"step":"PLAN","content":"This is a location-based weather query"}

{"step":"PLAN","content":"I need to use the weather API tool"}

{"step":"PLAN","content":"I will pass the city name Mumbai to get_weather"}

{"step":"TOOL","tool":"get_weather","input":"Mumbai","content":"Calling weather tool"}


{"step":"OBSERVE","content":"Tool returned: The weather in Mumbai is 🌦 +29°C"}

{"step":"OUTPUT","content":"The weather in Mumbai is 🌦 +29°C"}


"""

print("\n\n\n")

class myOutputFormat(BaseModel):
   step: str = Field(..., description="One of START, PLAN, TOOL, OBSERVE, OUTPUT")
   content:Optional[str] = Field(None, description="Content of the step")
   tool:Optional[str] = Field(None, description="Name of the tool to call")
   input:Optional[str] = Field(None, description="Input to the tool")
   

message_history = [
    {"role": "system", "content": SYSTEM_PROMPT}
]  

r = sr.Recognizer()

while True:
    with sr.Microphone() as source:   # ✅ mic inside loop
        print("\n🎤 Speak something...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        stt = r.recognize_google(audio)
        print("You said:", stt)
        message_history.append({"role": "user", "content": stt})   # ✅ send speech to AI

    except sr.UnknownValueError:
        print("❌ Could not understand.")
        continue
    except sr.RequestError as e:
        print(f"❌ Speech recognition error: {e}")
        continue


    while True:
       response = client.chat.completions.parse(
           model="gpt-4.1-mini",
           response_format=myOutputFormat,    
           messages=message_history
       )
       raw_result = response.choices[0].message.content
       message_history.append({"role": "assistant", "content": raw_result})
   
       parsed_result = response.choices[0].message.parsed
   
       
       if parsed_result.step == "START":
           print(parsed_result.content)
   
       elif parsed_result.step == "TOOL":
          tool_to_call = parsed_result.tool
   
          tool_to_input = parsed_result.input
          print(f"Calling tool: {tool_to_call} with input: {tool_to_input}") 
   
          tool_response = available_tools[tool_to_call](tool_to_input)
          print(f"Calling tool: {tool_to_call} with input: {tool_to_input}={tool_response}") 
   
          message_history.append({"role": "developer", "content": json.dumps(
         {"step": "OBSERVE", "content": f"{str(tool_to_call)} input: {str(tool_to_input)} output: {str(tool_response)}"}
   
            )})
          continue 
          
   
   
       elif parsed_result.step == "PLAN":
           print(parsed_result.content)         
           
       elif parsed_result.step == "OUTPUT":
           print(parsed_result.content)
           asyncio.run(tts(speech = parsed_result.content))
           break

