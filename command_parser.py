def parse_command(text):
    text = text.lower()

    # Exit
    if any(word in text for word in [
        "exit", "quit", "close", "goodbye", "bye"
    ]):
        return "exit"

    # Status
    if any(word in text for word in [
        "status",
        "health",
        "overview",
        "summary",
        "diagnose",
        "analyze",
        "how is my pc",
        "how is my computer",
        "how is my laptop",
        "check my pc",
        "check my laptop",
        "check my computer",
        "is everything okay",
        "system report"
    ]):
        return "status"

    # RAM
    if any(word in text for word in [
        "ram",
        "memory",
        "memory usage",
        "check memory",
        "how much ram",
        "available memory"
    ]):
        return "ram"

    # CPU
    if any(word in text for word in [
        "cpu",
        "processor",
        "processor usage",
        "cpu usage"
    ]):
        return "cpu"

    # Disk
    if any(word in text for word in [
        "disk",
        "storage",
        "hard drive",
        "ssd",
        "space",
        "free space"
    ]):
        return "disk"

    # Battery
    if any(word in text for word in [
        "battery",
        "power",
        "charge"
    ]):
        return "battery"

    return "unknown"