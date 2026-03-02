import json
from typing import List, Dict, Any
from langchain_core.tools import tool

MOCK_JIRA_DB = {
    "EMP-123": [
        {
            "ticket_id": "PRJ-101",
            "type": "Feature",
            "summary": "Implement OAuth2 Single Sign-On",
            "status": "Done",
            "story_points": 8,
            "resolution_notes": "Successfully integrated OAuth2 with Google/GitHub providers. Increased auth success rate by 15%."
        },
        {
            "ticket_id": "PRJ-142",
            "type": "Bug",
            "summary": "Fix memory leak in background worker",
            "status": "Done",
            "story_points": 5,
            "resolution_notes": "Identified and patched a memory leak in the Celery worker leading to a 40% reduction in worker restarts."
        },
        {
            "ticket_id": "PRJ-205",
            "type": "Tech Debt",
            "summary": "Migrate database from PostgreSQL 12 to 15",
            "status": "Done",
            "story_points": 13,
            "resolution_notes": "Led the migration with zero downtime. Improved query performance on core tables by 20%."
        },
        {
            "ticket_id": "PRJ-310",
            "type": "Feature",
            "summary": "Build real-time notification system",
            "status": "Done",
            "story_points": 8,
            "resolution_notes": "Architected WebSocket-based notification service handling 10k concurrent connections."
        },
        {
            "ticket_id": "PRJ-401",
            "type": "Leadership",
            "summary": "Mentor junior engineers during Q3",
            "status": "Done",
            "story_points": 0,
            "resolution_notes": "Mentored 2 junior engineers, pairing on 15 PRs and helping them onboard."
        }
    ]
}

@tool
def fetch_jira_tickets(employee_id: str, fiscal_year: str) -> str:
    """
    Fetches the Jira tickets completed by the employee during the specified fiscal year.
    
    Args:
        employee_id: The ID of the employee (e.g., 'EMP-123')
        fiscal_year: The fiscal year to query (e.g., '2023')
    
    Returns:
        JSON string of raw Jira tickets.
    """
    # In a real system, this would make an API call to Jira using JQL like:
    # "assignee = '{employee_id}' AND resolved >= '{fiscal_year}-01-01' AND resolved <= '{fiscal_year}-12-31'"
    print(f"[Tool] Fetching Jira tickets for {employee_id} in {fiscal_year}...")
    tickets = MOCK_JIRA_DB.get(employee_id, [])
    return json.dumps(tickets, indent=2)
