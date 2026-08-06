from system_monitor import get_system_status
from diagnosis import diagnose
from health_score import calculate_health
from advisor import create_report


def process_message(message):

    msg = message.lower().strip()

    if msg in [
        "status",
        "health",
        "how is my pc",
        "how is my computer",
        "check system",
        "system status"
    ]:

        status = get_system_status()

        health = calculate_health(status)

        issues = diagnose(status)

        return create_report(health, issues)

    elif "cpu" in msg:

        status = get_system_status()
        return f"Current CPU usage is {status['cpu']}%."

    elif "ram" in msg or "memory" in msg:

        status = get_system_status()
        return f"Current RAM usage is {status['ram']}%."

    elif "disk" in msg or "storage" in msg:

        status = get_system_status()
        return f"Current disk usage is {status['disk']}%."

    elif "battery" in msg:

        status = get_system_status()

        if status["battery"] is None:
            return "No battery detected."

        return f"Battery level is {status['battery']}%."

    elif msg in ["hello","hi","hey"]:

        return "Hello! I'm AI Administrator. How can I help you today?"

    else:

        return "I'm still learning. Try asking about your PC status, RAM, CPU, disk, or battery."