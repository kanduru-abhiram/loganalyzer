from investigator_agent.tools import (
    extract_failures,
    investigate_test,
)

from classifier_agent.tools import (
    classify_failure,
)

from report_agent.tools import (
    generate_triage_report,
    generate_bug_tickets,
    generate_summary,
    rank_failures,
)


def analyze_logs():
    """
    Complete orchestration flow.

    Investigator
        ↓
    Classifier
        ↓
    Report
    """

    failed_tests = extract_failures("pytest_run_1.log")

    evidence = []

    for test in failed_tests:
        evidence.append(
            investigate_test(test)
        )

    classifications = []

    for item in evidence:
        classifications.append(
            classify_failure(item)
        )

    ranked = rank_failures(classifications)

    report = generate_triage_report(ranked)

    bugs = generate_bug_tickets(ranked)

    summary = generate_summary(ranked)

    return {
        "summary": summary,
        "report": report,
        "bug_tickets": bugs,
        "classifications": ranked,
    }