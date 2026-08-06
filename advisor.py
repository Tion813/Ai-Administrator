def create_report(health_score, issues):
    """
    Creates a friendly system report.
    """

    report = []

    report.append("System analysis completed.\n")

    report.append(f"Overall System Health: {health_score}/100\n")

    if not issues:
        report.append("Everything looks healthy. No significant issues were detected.")
        return "\n".join(report)

    report.append(f"I found {len(issues)} issue(s):\n")

    for issue in issues:

        if issue["severity"] == "critical":
            icon = "🔴"

        elif issue["severity"] == "high":
            icon = "🟠"

        else:
            icon = "🟡"

        report.append(f"{icon} {issue['message']}")

    report.append("\nWould you like my recommendations?")

    return "\n".join(report)