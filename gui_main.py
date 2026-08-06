import tkinter as tk
from tkinter import scrolledtext, messagebox
from tkinter import ttk
from logger import log_activity
from actions import preview_delete_temp, delete_temp_files, preview_high_ram_apps, close_apps
from system_monitor import get_system_status
from decision_engine import analyze_status

# ----- Helper functions -----
def append_console(text):
    console_text.config(state='normal')
    console_text.insert(tk.END, text + "\n")
    console_text.see(tk.END)
    console_text.config(state='disabled')

def update_progress_bar(bar, value):
    bar['value'] = value
    # Color change
    if value < 60:
        bar_style.configure("green.Horizontal.TProgressbar", troughcolor='white', background='green')
        bar.config(style="green.Horizontal.TProgressbar")
    elif value < 85:
        bar_style.configure("yellow.Horizontal.TProgressbar", troughcolor='white', background='yellow')
        bar.config(style="yellow.Horizontal.TProgressbar")
    else:
        bar_style.configure("red.Horizontal.TProgressbar", troughcolor='white', background='red')
        bar.config(style="red.Horizontal.TProgressbar")

# ----- Safe quick check functions -----
def quick_ram():
    status = get_system_status()
    append_console(f"RAM usage: {status['ram']}%")
    update_progress_bar(ram_bar, status['ram'])
    if status['ram'] > 80:
        append_console(f"[WARNING] High RAM usage detected ({status['ram']}%)")

def quick_cpu():
    status = get_system_status()
    append_console(f"CPU usage: {status['cpu']}%")
    update_progress_bar(cpu_bar, status['cpu'])
    if status['cpu'] > 85:
        append_console(f"[WARNING] CPU usage is very high ({status['cpu']}%)")

def quick_disk():
    status = get_system_status()
    append_console(f"Disk usage: {status['disk']}%")
    update_progress_bar(disk_bar, status['disk'])
    if status['disk'] > 90:
        append_console(f"[WARNING] Disk space is almost full ({status['disk']}%)")

def quick_battery():
    status = get_system_status()
    if status['battery'] is not None:
        append_console(f"Battery level: {status['battery']}%")
        update_progress_bar(battery_bar, status['battery'])
        if status['battery'] < 20:
            append_console(f"[WARNING] Battery is low ({status['battery']}%)")
    else:
        append_console("No battery detected.")

# ----- Command handler for full status (with suggestions) -----
def handle_command(command_input):
    user_input = command_input.strip()
    append_console(f"You > {user_input}")

    if user_input.lower() == "exit":
        append_console("Shutting down AI Admin")
        log_activity(user_input, "Shutting down AI Admin")
        root.destroy()
        return

    if user_input.lower() == "status":
        status = get_system_status()
        append_console(str(status))

        update_progress_bar(ram_bar, status['ram'])
        update_progress_bar(cpu_bar, status['cpu'])
        update_progress_bar(disk_bar, status['disk'])
        if status['battery'] is not None:
            update_progress_bar(battery_bar, status['battery'])

        warnings, suggestions = analyze_status(status)

        for warning in warnings:
            append_console(f"[WARNING] {warning}")

        for suggestion in suggestions:
            append_console(f"[SUGGESTION] {suggestion}")

            if "disk" in suggestion.lower():
                files = preview_delete_temp()
                display_text = f"Files to be deleted ({len(files)}):\n" + "\n".join(files[:20])
                if len(files) > 20:
                    display_text += f"\n...and {len(files)-20} more files"
                append_console(display_text)

                decision = messagebox.askyesno("Delete Files", f"Do you want to delete {len(files)} files?")
                if decision:
                    deleted_count = delete_temp_files(files)
                    append_console(f"Deleted {deleted_count} files/folders")
                else:
                    append_console("Deletion skipped.")

            elif "ram" in suggestion.lower():
                apps = preview_high_ram_apps()
                display_text = "Apps using high RAM:\n" + "\n".join([f"{name}: {mem:.2f} MB" for name, mem in apps])
                append_console(display_text)

                decision = messagebox.askyesno("Close Apps", "Do you want to close these apps?")
                if decision:
                    closed = close_apps(apps)
                    append_console(f"Closed apps: {', '.join(closed)}")
                else:
                    append_console("No apps were closed.")

            else:
                decision = messagebox.askyesno("Perform Action", suggestion)
                if decision:
                    append_console("Action performed!")
                else:
                    append_console("Action skipped.")

        log_activity(user_input, str(status) + " | " + " | ".join(warnings + suggestions))

    else:
        append_console(f"[INFO] Unknown command: {user_input}")

# ----- Auto-update function -----
def auto_update():
    status = get_system_status()
    update_progress_bar(ram_bar, status['ram'])
    update_progress_bar(cpu_bar, status['cpu'])
    update_progress_bar(disk_bar, status['disk'])
    if status['battery'] is not None:
        update_progress_bar(battery_bar, status['battery'])

    # Only log warnings to console if thresholds are crossed
    if status['ram'] > 80:
        append_console(f"[AUTO-WARNING] High RAM usage: {status['ram']}%")
    if status['cpu'] > 85:
        append_console(f"[AUTO-WARNING] High CPU usage: {status['cpu']}%")
    if status['disk'] > 99:
        append_console(f"[AUTO-WARNING] Disk almost full: {status['disk']}%")
    if status['battery'] is not None and status['battery'] < 20:
        append_console(f"[AUTO-WARNING] Low battery: {status['battery']}%")

    # Schedule next update in 3000ms (3 seconds)
    root.after(3000, auto_update)

# ----- Tkinter GUI -----
root = tk.Tk()
root.title("AI Admin Live Dashboard")
root.geometry("800x550")

# Progress bar style
bar_style = ttk.Style()
bar_style.theme_use('default')
bar_style.configure("green.Horizontal.TProgressbar", troughcolor='white', background='green')
bar_style.configure("yellow.Horizontal.TProgressbar", troughcolor='white', background='yellow')
bar_style.configure("red.Horizontal.TProgressbar", troughcolor='white', background='red')

# Console panel
console_text = scrolledtext.ScrolledText(root, state='disabled', wrap='word', height=15)
console_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

# Progress bars
progress_frame = tk.Frame(root)
progress_frame.pack(fill=tk.X, padx=5, pady=5)

tk.Label(progress_frame, text="RAM").grid(row=0, column=0, sticky="w")
ram_bar = ttk.Progressbar(progress_frame, length=200, maximum=100)
ram_bar.grid(row=0, column=1, padx=5, pady=2)

tk.Label(progress_frame, text="CPU").grid(row=1, column=0, sticky="w")
cpu_bar = ttk.Progressbar(progress_frame, length=200, maximum=100)
cpu_bar.grid(row=1, column=1, padx=5, pady=2)

tk.Label(progress_frame, text="Disk").grid(row=2, column=0, sticky="w")
disk_bar = ttk.Progressbar(progress_frame, length=200, maximum=100)
disk_bar.grid(row=2, column=1, padx=5, pady=2)

tk.Label(progress_frame, text="Battery").grid(row=3, column=0, sticky="w")
battery_bar = ttk.Progressbar(progress_frame, length=200, maximum=100)
battery_bar.grid(row=3, column=1, padx=5, pady=2)

# Command entry
entry_frame = tk.Frame(root)
entry_frame.pack(fill=tk.X, padx=5, pady=5)

command_var = tk.StringVar()
command_entry = tk.Entry(entry_frame, textvariable=command_var)
command_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

def submit_command(event=None):
    cmd = command_var.get()
    if cmd:
        handle_command(cmd)
        command_var.set("")

command_entry.bind("<Return>", submit_command)
tk.Button(entry_frame, text="Run Command", command=submit_command).pack(side=tk.LEFT, padx=5)

# Quick check buttons
button_frame = tk.Frame(root)
button_frame.pack(fill=tk.X, padx=5, pady=5)

tk.Button(button_frame, text="Check RAM", command=quick_ram).pack(side=tk.LEFT, padx=2)
tk.Button(button_frame, text="Check CPU", command=quick_cpu).pack(side=tk.LEFT, padx=2)
tk.Button(button_frame, text="Check Disk", command=quick_disk).pack(side=tk.LEFT, padx=2)
tk.Button(button_frame, text="Check Battery", command=quick_battery).pack(side=tk.LEFT, padx=2)

append_console("AI Admin Live Dashboard running. Buttons are safe checks; type 'status' for full suggestions.")

# Start auto-update loop
root.after(1000, auto_update)  # first update after 1 second
root.mainloop()
