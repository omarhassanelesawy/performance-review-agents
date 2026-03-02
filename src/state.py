from typing import TypedDict, List, Dict, Any

class AgentState(TypedDict):
    employee_id: str
    fiscal_year: str
    raw_tickets: List[Dict[str, Any]]
    analysis_report: str
    final_review: str
