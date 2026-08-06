import customtkinter as ctk

from ui.widgets import StatusCard
from system_monitor import get_system_status

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.geometry("950x300")
app.title("AI Admin Dashboard Test")

cpu = StatusCard(app, "CPU")
cpu.pack(side="left", padx=20, pady=20)

ram = StatusCard(app, "RAM")
ram.pack(side="left", padx=20, pady=20)

disk = StatusCard(app, "Disk")
disk.pack(side="left", padx=20, pady=20)

battery = StatusCard(app, "Battery")
battery.pack(side="left", padx=20, pady=20)


def refresh():
    status = get_system_status()

    cpu.update(status["cpu"])
    ram.update(status["ram"])
    disk.update(status["disk"])

    if status["battery"] is not None:
        battery.update(status["battery"])
    else:
        battery.value.configure(text="N/A")
        battery.progress.set(0)
        battery.status.configure(text="Desktop")

    app.after(1000, refresh)


refresh()

app.mainloop()