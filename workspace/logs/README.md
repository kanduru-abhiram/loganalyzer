# Problem 3 — Log Analyser: Log Bundle

This bundle contains logs from **three consecutive nightly CI runs** of the same automated test suite for an e-commerce app, plus a backend server log and a recent-changes note.

## Files

- `run_001/pytest_run.log` — nightly run, 2026-08-01
- `run_002/pytest_run.log` — nightly run, 2026-08-02
- `run_003/pytest_run.log` — nightly run, 2026-08-03
- `app_server.log` — backend application/server log covering the same window
- `recent_changes.md` — summary of code changes deployed during this window (useful for correlating failures to a diff)

## Your task

Build an agent that ingests these logs and produces a **triage report** that, for each failing test, classifies the failure as one of:

- **Real bug** — a genuine defect in the application.
- **Flaky** — non-deterministic; passes and fails without a code change.
- **Environment** — caused by infrastructure/dependencies (DB down, external service unavailable, network).
- **Test-code issue** — the test itself is broken or out of date (e.g., a stale selector after a UI change).

For each, provide a short **root-cause summary**. The agent should investigate iteratively — pulling relevant slices, correlating across runs and across the server log — rather than summarizing top to bottom in one pass.

## Minimum bar

Correctly classifies the failures and outputs a readable report.

## Stretch

- Correlate a failure to the change described in `recent_changes.md`.
- Draft bug tickets for the real defects.
- Detect flakiness by comparing outcomes across the three runs.
- Rank failures by severity.
