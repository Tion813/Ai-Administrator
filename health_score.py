def calculate_health(status):
    score = 100

    score -= max(0, status["cpu"] - 60) * 0.4
    score -= max(0, status["ram"] - 60) * 0.5
    score -= max(0, status["disk"] - 70) * 1.2

    battery = status.get("battery")

    if battery is not None and battery < 30:
        score -= (30 - battery) * 0.5

    return max(0, round(score))