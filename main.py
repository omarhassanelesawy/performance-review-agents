import os
from dotenv import load_dotenv

# Load environment variables before importing other modules
load_dotenv()

from src.graph import build_graph

def main():
    if "AI_API_KEY" not in os.environ or not os.environ["AI_API_KEY"]:
        print("Error: AI_API_KEY is not set. Please add your key (e.g. from Groq, Kimi, or OpenAI) to the .env file.")
        return

    # Initialize the multi-agent graph
    app = build_graph()
    
    # Define our inputs
    employee_id = "EMP-123"
    fiscal_year = "2023"
    
    print(f"Starting Multi-Agent Performance Review Process for {employee_id} ({fiscal_year})...\n")
    
    # The initial state passed to the graph
    initial_state = {
        "employee_id": employee_id,
        "fiscal_year": fiscal_year,
        "raw_tickets": [],
        "analysis_report": "",
        "final_review": ""
    }
    
    # Execute the graph
    # Depending on the LangGraph version and setup, we invoke the compiled app.
    final_state = app.invoke(initial_state)
    
    print("\n" + "="*50)
    print("FINAL PERFORMANCE REVIEW DOCUMENT")
    print("="*50 + "\n")
    print(final_state["final_review"])
    
if __name__ == "__main__":
    main()
