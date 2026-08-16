from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "workspace" / "logs"


def read_log(file_name: str) -> str:
    """
    Read any file from workspace/logs
    """

    file_path = LOG_DIR / file_name

    if not file_path.exists():
        return f"File '{file_name}' not found."

    return file_path.read_text(
        encoding="utf-8",
        errors="ignore"
    )


def extract_failures(file_name: str):
    """
    Extract all failed tests from a pytest log.
    """

    log = read_log(file_name)

    pattern = r"FAILED\s+(tests/[^\s]+)"

    failures = re.findall(pattern, log)

    return failures


def compare_runs(test_name: str):
    """
    Compare a test across all three runs.
    """

    runs = [
        "pytest_run_1.log",
        "pytest_run_2.log",
        "pytest_run_3.log",
    ]

    result = {}

    for run in runs:

        log = read_log(run)

        if f"FAILED {test_name}" in log:
            result[run] = "FAILED"

        elif test_name in log:
            result[run] = "PASSED"

        else:
            result[run] = "NOT FOUND"

    return result


def search_server_log(keyword: str):
    """
    Search app_server.log
    """

    log = read_log("app_server.log")

    matches = []

    for line in log.splitlines():

        if keyword.lower() in line.lower():

            matches.append(line)

    return matches


def read_recent_changes():
    """
    Read deployment notes.
    """

    return read_log("recent_changes.md")


def investigate_test(test_name: str):
    """
    Collect evidence for one failed test.
    """

    comparison = compare_runs(test_name)

    server_log = search_server_log(test_name)

    changes = read_recent_changes()

    return {
        "test": test_name,
        "comparison": comparison,
        "server_log": server_log,
        "recent_changes": changes,
    }