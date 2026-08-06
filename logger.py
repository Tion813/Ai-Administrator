import datetime
import os

LOG_FILE = os.path.join(os.path.dirname(__file__), "activity.log")

def log_activity(user_input, response):
    try:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(LOG_FILE, "a") as f:
            f.write(f"[{timestamp}] You: {user_input}\n")
            f.write(f"[{timestamp}] AI: {response}\n\n")
    except PermissionError:
        print("[red]Could not write to log file. Check folder permissions.[/red]")
