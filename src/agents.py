import os
import json
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from .state import AgentState
from .tools import fetch_jira_tickets

def get_llm():
    """
    Initialize LLM using standard logic.
    Using a function prevents import-time crashes if the API key isn't set yet.
    """
    llm_model = os.getenv("MODEL_NAME", "gpt-4o")
    # Using base_url if provided in .env (e.g. for Kimi or Groq), otherwise falls back to OpenAI
    base_url = os.getenv("AI_API_BASE")
    api_key = os.getenv("AI_API_KEY")
    kwargs = {"model": llm_model, "temperature": 0.2}
    if base_url:
        kwargs["base_url"] = base_url
    if api_key:
        kwargs["api_key"] = api_key
        
    return ChatOpenAI(**kwargs)

def extractor_node(state: AgentState) -> dict:
    """
    Node 1: Fetches the raw Jira tickets for the employee.
    """
    print(f"--- [Extractor Node] Fetching tickets for {state['employee_id']} ---")
    
    # We call the tool directly here. In a more complex setup, it could be an LLM tool call.
    # For this system, we know exactly what tool to call.
    raw_tickets_json = fetch_jira_tickets.invoke(
        {"employee_id": state["employee_id"], "fiscal_year": state["fiscal_year"]}
    )
    
    # Parse the JSON string back to a list of dicts to store in the state
    try:
        raw_tickets = json.loads(raw_tickets_json)
    except json.JSONDecodeError:
        raw_tickets = []
        
    return {"raw_tickets": raw_tickets}


def analyst_node(state: AgentState) -> dict:
    """
    Node 2: Analyzes the raw tickets, categorizes them, and extracts key achievements.
    """
    print(f"--- [Analyst Node] Analyzing tickets for {state['employee_id']} ---")
    
    raw_tickets = state.get("raw_tickets", [])
    if not raw_tickets:
        return {"analysis_report": "No tickets found for this fiscal year."}
    
    system_msg = SystemMessage(
        content=(
            "You are a Performance Analyst. Your job is to analyze a list of Jira tickets "
            "completed by an employee during a fiscal year. "
            "Group the work by category (Feature, Bug, Tech Debt, Leadership). "
            "Summarize the most impactful achievements, extracting metrics (e.g., percentages, counts) "
            "if available in the resolution notes. Output a clean, objective analytical report."
        )
    )
    
    tickets_str = json.dumps(raw_tickets, indent=2)
    human_msg = HumanMessage(content=f"Here are the tickets:\n{tickets_str}")
    
    response = get_llm().invoke([system_msg, human_msg])
    
    return {"analysis_report": response.content}


def coach_node(state: AgentState) -> dict:
    """
    Node 3: Takes the analysis report and drafts a comprehensive performance review document 
    with talking points for the end-of-year discussion.
    """
    print(f"--- [Coach Node] Drafting final review for {state['employee_id']} ---")
    
    analysis_report = state.get("analysis_report", "")
    
    system_msg = SystemMessage(
        content=(
            "You are an empathetic and professional Review Coach. Your job is to take an analytical "
            "report of an employee's performance over the fiscal year and turn it into a final "
            "performance review document. "
            "The document should include:\n"
            "1. An encouraging Executive Summary\n"
            "2. Key Accomplishments (highlighting metrics)\n"
            "3. Suggested Talking Points for the employee to use in their end-of-year meeting with their manager.\n"
            "Format the output elegantly in Markdown."
        )
    )
    
    human_msg = HumanMessage(
        content=f"Here is the analytical report for the fiscal year:\n\n{analysis_report}"
    )
    
    response = get_llm().invoke([system_msg, human_msg])
    
    return {"final_review": response.content}
