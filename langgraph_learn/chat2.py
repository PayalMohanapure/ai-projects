from dotenv import load_dotenv
from typing_extensions import TypedDict
from typing import Optional,Literal
from langgraph.graph import StateGraph,START, END
from openai import OpenAI

load_dotenv()

client= OpenAI()

class State(TypedDict):
    user_query: str
    llm_output: Optional[str]
    is_good: Optional[bool]



def chatbot(state:State):

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{
            "role": "user",
            "content": state.get("user_query")
        }]
    )
    
    state["llm_output"] = response.choices[0].message.content
    return state

def evaluate_response(state:State)->Literal["chatbot_gemini", "endnode"]:
    # if response is too short, ask a second model to elaborate
    if state.get("llm_output") and len(state["llm_output"]) < 100:
        return "chatbot_gemini"
    return "endnode"

def chatbot_gemini(state:State):
    # second pass: ask for a more detailed answer
    prompt = f"The previous answer was too brief. Please elaborate:\n{state.get('llm_output')}"
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": prompt
        }]
    )
    state["llm_output"] = response.choices[0].message.content
    return state


def endnode(state:State):
    print("\n\n\nEnd node reached.", state)
    return state

graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("chatbot_gemini", chatbot_gemini)
graph_builder.add_node("endnode", endnode)  
graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", evaluate_response)

graph_builder.add_edge("chatbot_gemini", "endnode")
graph_builder.add_edge("endnode", END)
graph =  graph_builder.compile()
user_query = input("You: ")
updated_state  = graph.invoke(State({"user_query": user_query}))
print("\n\n\nFinal State:", updated_state)
