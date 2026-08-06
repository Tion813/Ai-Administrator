import psutil

def get_system_status():
    battery = psutil.sensors_battery()

    return {
        "cpu": psutil.cpu_percent(interval=1),
        "ram": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent,
        "battery": battery.percent if battery else None
    }


if __name__ == "__main__":
    print(get_system_status())