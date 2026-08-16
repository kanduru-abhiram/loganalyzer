from google.adk.agents import Agent

from .tools import (
    read_log,
    extract_failures,
    compare_runs,
    search_server_log,
    read_recent_changes,
    investigate_test,
)

root_agent = Agent(
    name="investigator_agent",
    model="gemini-3.1-flash-lite",
    description="Investigates CI logs.",
    instruction="""
You are a QA Investigation Agent.

Always use tools.

Workflow:

1. If user asks to read a log,
   call read_log()

2. If user asks for failures,
   call extract_failures()

3. If user asks about one test,
   call investigate_test()

4. If user asks to compare runs,
   call compare_runs()

Never classify.

Never determine root cause.

Never generate bug tickets.

Collect evidence only.
""",
    tools=[
        read_log,
        extract_failures,
        compare_runs,
        search_server_log,
        read_recent_changes,
        investigate_test,
    ],
)