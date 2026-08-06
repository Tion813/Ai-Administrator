import keyboard
import subprocess
import os

# Path to your AI GUI script
AI_PATH = r"C:\Users\User\Desktop\ai_admin\gui_main_live.py"

def launch_ai():
    print("Launching AI Admin...")
    # Use python to run the GUI script
    subprocess.Popen(["python", AI_PATH])

# Set hotkey: Ctrl + Alt + A
keyboard.add_hotkey('ctrl+alt+a', launch_ai)

print("Hotkey set: Ctrl+Alt+A to launch AI Admin")
keyboard.wait()  # Keep the script running
