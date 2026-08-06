def diagnose(status):
    """
    Looks at the current system status and returns a list of issues.
    """

    issues = []

    if status["cpu"] >= 85:
        issues.append({
            "type": "cpu",
            "severity": "high",
            "message": "CPU usage is unusually high."
        })

    if status["ram"] >= 80:
        issues.append({
            "type": "ram",
            "severity": "medium",
            "message": "Memory usage is becoming high."
        })

    if status["disk"] >= 90:
        issues.append({
            "type": "disk",
            "severity": "critical",
            "message": "Storage is almost full."
        })

    battery = status.get("battery")

    if battery is not None and battery <= 20:
        issues.append({
            "type": "battery",
            "severity": "medium",
            "message": "Battery level is low."
        })

    return issues