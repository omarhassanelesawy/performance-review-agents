from langgraph.graph import StateGraph, START, END
from .state import AgentState
from .agents import extractor_node, analyst_node, coach_node

def build_graph() -> StateGraph:
    """
    Stitches together the Extractor, Analyst, and Coach nodes into a LangGraph workflow.
    """
    # Initialize the graph with our state schema
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("extractor", extractor_node)
    workflow.add_node("analyst", analyst_node)
    workflow.add_node("coach", coach_node)
    
    # Define the edges (the flow of the graph)
    workflow.add_edge(START, "extractor")
    workflow.add_edge("extractor", "analyst")
    workflow.add_edge("analyst", "coach")
    workflow.add_edge("coach", END)
    
    # Compile the graph
    app = workflow.compile()
    
    return app
