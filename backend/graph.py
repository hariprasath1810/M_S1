import os
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START
import google.generativeai as genai
from langgraph_checkpoint_sqlite import SqliteSaver
from data import generate_synthetic_data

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
    synthetic_data = generate_synthetic_data()
    context = f"""
    Here is the current state of our system:
    AI Analysis: {synthetic_data['ai_analysis']}
    Workforce Heatmap: {synthetic_data['workforce_heatmap']}
    Demand Forecast: {synthetic_data['demand_forecast']}
    Capacity Gantt Chart: {synthetic_data['capacity_gantt']}
    Disruption Management: {synthetic_data['disruption_management']}
    Capacity Planning: {synthetic_data['capacity_planning']}
    """
    prompt = f"{context}\n\nBased on the data above, please respond to the following user request: {state['input']}"
    response = model.generate_content(prompt)
    return {"output": response.text}

# Create the graph
builder = StateGraph(AgentState)
builder.add_node("smart_brain", smart_brain)
builder.add_edge(START, "smart_brain")
builder.add_edge("smart_brain", "__end__")

memory = SqliteSaver.from_conn_string(":memory:")
graph = builder.compile(checkpointer=memory)
