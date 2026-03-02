# Multi-Agent Performance Review System 🤖📈

A robust, multi-agent AI system built to automate and enhance end-of-year employee performance reviews. By seamlessly analyzing a fiscal year's worth of Jira tickets, this system extracts metrics, categorizes workstreams, and drafts a comprehensive, empathetic performance review with actionable talking points.

## 🌟 Overview
At the end of the fiscal year, performance review discussions often lack concrete data because tracking specific achievements sprint-by-sprint is tedious. 

This project solves this real-world problem by employing a **LangGraph-orchestrated Multi-Agent Workflow**. 
Rather than relying on a single prompt, the system divides the cognitive load across three specialized AI agents that collaborate to produce high-quality, professional feedback.

## 🏗️ Architecture & Agent Roles

The pipeline is modeled as a State Graph where information flows sequentially:

1. 📥 **Extractor Agent (`extractor_node`)**
   - Connects to the data source (simulated Jira API) using a dedicated Tool.
   - Fetches all tickets resolved by the employee during the given fiscal year.

2. 🧠 **Performance Analyst Agent (`analyst_node`)**
   - Ingests the raw ticket data.
   - Categorizes the work (Features, Tech Debt, Bugs, Mentorship).
   - Extracts hard quantitative metrics (e.g., "Increased success rate by 15%").
   - Outputs an objective, analytical report into the graph state.

3. ✍️ **Review Coach Agent (`coach_node`)**
   - Receives the Analyst's report.
   - Drafts an empathetic, human-readable Performance Review Document.
   - Generates specific, strategic talking points for the employee's 1:1 manager meeting.

## 🛠️ Tech Stack
- **LangChain & LangGraph**: Core framework for agent orchestration, state management, and tool binding.
- **LLM Independence**: Configured to work seamlessly with **OpenAI**, **Groq** (Llama 3), or **Moonshot (Kimi)**, demonstrating flexibility across proprietary and open-source models.
- **Python**: Core application logic and environment management.

## 🚀 Getting Started

### 1. Clone & Setup
```bash
git clone https://github.com/your-username/performance-review-agents.git
cd performance-review-agents

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment
Copy the example environment file:
```bash
cp .env.example .env
```

Open `.env` and configure your preferred AI provider. This project supports free, lightning-fast inference using Groq, or standard OpenAI endpoints:

```env
# Example using Groq (Free & Fast)
AI_API_BASE="https://api.groq.com/openai/v1"
AI_API_KEY="gsk_your_api_key"
MODEL_NAME="llama3-8b-8192"
```

### 3. Execution
Run the orchestrator:
```bash
python main.py
```
*The console will print out the reasoning steps of each agent before outputting the final Markdown-formatted Performance Review.*

---
*Built as a technical showcase for Multi-Agent System architecture.*
