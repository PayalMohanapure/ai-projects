from dotenv import load_dotenv
from typing_extensions import TypedDict
from typing import Annotated

from pymongo import MongoClient
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.mongodb import MongoDBSaver

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

load_dotenv()

llm = ChatOpenAI(model="gpt-4.1-mini")

class State(TypedDict):
    messages: Annotated[list, add_messages]

def chatbot(state: State):
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

def run():
    mongo_client = MongoClient("mongodb://localhost:27017")

    checkpointer = MongoDBSaver(
        mongo_client,
        db_name="checkpointing_db",
        collection_name="checkpoints"
    )

    graph = graph_builder.compile(checkpointer=checkpointer)

    thread_id = input("Enter thread ID (press Enter for 'default'): ").strip() or "default"
    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    user_message = input("You: ").strip()
    for chunk in graph.stream(
        {"messages": [HumanMessage(content=user_message)]},
        config,
        stream_mode="values"
    ):
        chunk["messages"][-1].pretty_print()

    mongo_client.close()

if __name__ == "__main__":
    run()
