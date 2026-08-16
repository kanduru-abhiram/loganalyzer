from google.adk.agents import Agent

from .tools import (
    generate_triage_report,
    generate_bug_tickets,
    rank_failures,
    generate_summary,
)

root_agent = Agent(
    name="report_agent",
    model="gemini-3.1-flash-lite",
    description="Generates QA reports.",
    instruction="""
You are the QA Report Agent.

Input will be classified failures.

Generate:

1. Markdown report

2. Bug tickets

3. Severity ranking

4. Summary

Do not inspect logs.

Do not classify.

Do not change categories.

Only format the results.
""",
    tools=[
        generate_triage_report,
        generate_bug_tickets,
        rank_failures,
        generate_summary,
    ],
)