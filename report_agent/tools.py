from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)


def generate_triage_report(classifications):
    """
    Generate a markdown triage report.
    """

    report = []

    report.append("# QA Triage Report\n")

    report.append("| Test | Category | Confidence | Reason |")
    report.append("|------|----------|------------|--------|")

    for item in classifications:

        report.append(
            f"| {item['test']} | "
            f"{item['category']} | "
            f"{item['confidence']} | "
            f"{item['reason']} |"
        )

    markdown = "\n".join(report)

    report_file = REPORT_DIR / "triage_report.md"

    report_file.write_text(markdown)

    return markdown


def generate_bug_tickets(classifications):
    """
    Generate bug tickets for Real Bugs.
    """

    tickets = []

    for item in classifications:

        if item["category"] != "Real Bug":
            continue

        ticket = f"""
## {item['test']}

**Category**

{item['category']}

**Severity**

High

**Reason**

{item['reason']}

**Suggested Owner**

Development Team

---
"""

        tickets.append(ticket)

    bug_report = "\n".join(tickets)

    bug_file = REPORT_DIR / "bug_tickets.md"

    bug_file.write_text(bug_report)

    return bug_report


def rank_failures(classifications):
    """
    Rank failures by severity.
    """

    severity_order = {
        "Real Bug": 1,
        "Environment": 2,
        "Flaky": 3,
        "Test Code Issue": 4,
    }

    ranked = sorted(
        classifications,
        key=lambda x: severity_order.get(
            x["category"],
            99
        )
    )

    return ranked


def generate_summary(classifications):
    """
    Generate a summary.
    """

    summary = {
        "Real Bug": 0,
        "Environment": 0,
        "Flaky": 0,
        "Test Code Issue": 0,
    }

    for item in classifications:

        category = item["category"]

        summary[category] += 1

    return summary