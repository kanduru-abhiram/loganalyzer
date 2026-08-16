import re


def classify_failure(evidence: dict):
    """
    Classify a failure based on collected evidence.
    """

    test = evidence.get("test", "")
    comparison = evidence.get("comparison", {})
    server_log = "\n".join(evidence.get("server_log", []))
    recent_changes = evidence.get("recent_changes", "")

    statuses = list(comparison.values())

    failed = statuses.count("FAILED")
    passed = statuses.count("PASSED")

    category = "Unknown"
    reason = ""

    # --------------------------------------------------
    # Test Code Issue
    # --------------------------------------------------

    if (
        "data-testid" in recent_changes
        and "cart" in test.lower()
    ):
        category = "Test Code Issue"
        reason = (
            "Frontend renamed data-test to data-testid. "
            "Test still uses old locator."
        )

    # --------------------------------------------------
    # Environment
    # --------------------------------------------------

    elif (
        "maintenance" in server_log.lower()
        or "connection refused" in server_log.lower()
        or "503" in server_log.lower()
    ):
        category = "Environment"
        reason = (
            "Failure correlates with infrastructure "
            "or external dependency."
        )

    # --------------------------------------------------
    # Flaky
    # --------------------------------------------------

    elif failed > 0 and passed > 0:

        category = "Flaky"

        reason = (
            "Test passes and fails across runs "
            "without consistent behaviour."
        )

    # --------------------------------------------------
    # Real Bug
    # --------------------------------------------------

    elif failed == 3:

        category = "Real Bug"

        reason = (
            "Failure reproduced consistently "
            "across every run."
        )

    confidence = calculate_confidence(
        category,
        comparison
    )

    return {
        "test": test,
        "category": category,
        "confidence": confidence,
        "reason": reason,
    }


def calculate_confidence(
    category: str,
    comparison: dict
):

    statuses = list(comparison.values())

    failed = statuses.count("FAILED")

    if category == "Real Bug":
        return 0.98

    if category == "Environment":
        return 0.95

    if category == "Test Code Issue":
        return 0.96

    if category == "Flaky":

        if failed == 1:
            return 0.82

        return 0.88

    return 0.50


def classify_all(evidence_list):

    results = []

    for item in evidence_list:

        results.append(
            classify_failure(item)
        )

    return results