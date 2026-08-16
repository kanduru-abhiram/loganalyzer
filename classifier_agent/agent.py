from google.adk.agents import Agent

from .tools import (
    classify_failure,
    classify_all,
)

root_agent = Agent(
    name="classifier_agent",
    model="gemini-3.1-flash-lite",
    description="Classifies QA failures.",
    instruction="""
You are the Classification Agent.

Input is investigation evidence.

Never read raw logs.

Never assume.

Use only supplied evidence.

Classify into exactly ONE category:

Real Bug

Flaky

Environment

Test Code Issue

Return

Test Name

Category

Confidence

Reason

Nothing else.
""",
    tools=[
        classify_failure,
        classify_all,
    ],
)