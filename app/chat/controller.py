import os
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI

# The library automatically uses the key from the environment variable
llm = ChatGoogleGenerativeAI(model="gemini-2.5-pro", temperature=0.7)

# ... (define your agent state, nodes, and graph logic using LangGraph) ...
    
# Example of using the llm within a LangGraph node:
def call_model(state):
    response = llm.invoke(state["messages"])
    return {"messages": [response]}
