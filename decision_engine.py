def analyze_status(status):
    warnings = []
    suggestions = []

    # RAM
    if status["ram"] > 80:
        warnings.append(f"High RAM usage detected ({status['ram']}%)")
        suggestions.append("Consider closing heavy applications to reduce RAM usage.")

    # CPU
    if status["cpu"] > 85:
        warnings.append(f"CPU usage is very high ({status['cpu']}%)")
        suggestions.append("Try closing unnecessary processes to lower CPU usage.")

    # Disk
    if status["disk"] > 90:
        warnings.append(f"Disk space is almost full ({status['disk']}%)")
        suggestions.append("Delete temporary files or move data to free up disk space.")

    # Battery
    if status["battery"] is not None and status["battery"] < 20:
        warnings.append(f"Battery is low ({status['battery']}%)")
        suggestions.append("Plug in your charger soon to avoid shutdown.")

    if not warnings:
        warnings.append("All systems are running smoothly ✅")

    return warnings, suggestions
