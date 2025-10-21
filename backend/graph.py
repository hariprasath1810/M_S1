import os
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START
import google.generativeai as genai
from langgraph_checkpoint_sqlite import SqliteSaver

# Configure the generative model
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-2.5-flash')

class AgentState(TypedDict):
    """
    The state of the graph.
    """
    input: str
    output: str

def smart_brain(state: AgentState):
    """
    The "Smart Brain" agent.
    """
    response = model.generate_content(state['input'])
    return {"output": response.text}

# Create the graph
builder = StateGraph(AgentState)
builder.add_node("smart_brain", smart_brain)
builder.add_edge(START, "smart_brain")
builder.add_edge("smart_brain", "__end__")

memory = SqliteSaver.from_conn_string(":memory:")
graph = builder.compile(checkpointer=memory)
