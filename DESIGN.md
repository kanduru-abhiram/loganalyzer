# Log Analyzer Agent – Design Write-up

## 1. Problem Statement

Modern CI/CD pipelines generate large volumes of execution logs during automated testing. Manually identifying the root cause of failures is time-consuming and often requires correlating information across multiple test runs, backend logs, and recent code changes.

The objective of this project is to build an Agentic AI system capable of automatically investigating CI failures and classifying them into one of the following categories:

- Real Bug
- Flaky Test
- Environment Issue
- Test-Code Issue

The generated triage report enables developers, QA engineers, and DevOps teams to quickly identify ownership and prioritize fixes.

---

# 2. Solution Overview

The solution was implemented using Google Agent Development Kit (Google ADK) with a multi-agent architecture.

Instead of a single agent performing every task, the responsibilities are divided among specialized agents.

The workflow is:

User

↓

Main Orchestrator Agent

↓

Investigator Agent

↓

Classifier Agent

↓

Report Agent

↓

Final QA Triage Report

Each agent performs one dedicated responsibility, making the solution modular, maintainable, and extensible.

---

# 3. Agent Architecture

## Main Orchestrator

Responsibilities

- Receives the user's request.
- Coordinates the overall workflow.
- Invokes Investigator, Classifier, and Report agents.
- Returns the final result.

---

## Investigator Agent

Responsibilities

- Reads pytest execution logs.
- Extracts failed test cases.
- Compares failures across multiple CI runs.
- Correlates failures with:
  - app_server.log
  - recent_changes.md
- Produces structured investigation evidence.

Output

- Investigation evidence for each failed test.

---

## Classifier Agent

Responsibilities

Consumes investigation evidence and classifies every failure into exactly one category.

Classification Categories

- Real Bug
- Flaky
- Environment
- Test-Code Issue

The classification is based on:

- Failure consistency
- Infrastructure events
- Deployment changes
- Cross-run comparison

Output

Classification results with confidence score and reasoning.

---

## Report Agent

Responsibilities

Generates:

- QA Triage Report
- Bug Tickets
- Summary Statistics
- Severity Ranking

Output

Markdown reports saved inside the reports folder.

---

# 4. Tool Design

The project uses ADK Function Tools.

Investigator Tools

- read_log()
- extract_failures()
- compare_runs()
- search_server_log()
- read_recent_changes()
- investigate_test()

Classifier Tools

- classify_failure()
- calculate_confidence()

Report Tools

- generate_triage_report()
- generate_bug_tickets()
- rank_failures()
- generate_summary()

Each tool performs a single responsibility and can be reused independently.

---

# 5. Prompt Design

Each agent has its own instruction prompt.

Investigator Prompt

Focuses on gathering evidence only.

The agent is instructed to:

- Read logs
- Compare multiple runs
- Search server logs
- Read deployment notes

The investigator never performs classification.

Classifier Prompt

Uses only the supplied investigation evidence.

The classifier never reads raw logs directly and assigns exactly one category.

Report Prompt

Formats classified data into readable reports and bug tickets without modifying the classifications.

---

# 6. Future Improvements

Potential future enhancements include:

- Automatic Jira bug creation
- Dashboard visualization
- Historical trend analysis
- CI pipeline integration

---

# 7. Conclusion

The project demonstrates how Agentic AI can automate failure investigation by combining multiple specialized agents.

Instead of simply summarizing logs, the system investigates failures, correlates evidence across multiple sources, classifies failures, and generates actionable reports.

The modular architecture allows future expansion while keeping each agent focused on a single responsibility.