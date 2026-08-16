from google.adk.agents import Agent

from .tools import analyze_logs

root_agent = Agent(
    name="main_orchestrator",
    model="gemini-3.1-flash-lite",
    description="Main QA Orchestrator Agent",
    instruction="""
You are the Main Orchestrator.

You never investigate logs yourself.

Always use analyze_logs().

Workflow:

1. Ask Investigator Agent to gather evidence.

2. Ask Classifier Agent to classify.

3. Ask Report Agent to generate report.

Return:

• Summary

• Classification Table

• Markdown Report

• Bug Tickets
""",
    tools=[
        analyze_logs
    ],
)