from ui.large_files import LargeFiles
from ui.optimizer import Optimizer
import customtkinter as ctk

from ui.sidebar import Sidebar
from ui.dashboard import Dashboard
from ui.chat import ChatPanel

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.geometry("1450x850")
app.title("AI Administrator")


# -----------------------------
# Switch pages
# -----------------------------
def show_page(page):

    dashboard.pack_forget()
    chat.pack_forget()
    optimizer.pack_forget()
    large_files.pack_forget()
    placeholder.pack_forget()

    if page == "dashboard":
        dashboard.pack(fill="both", expand=True)

    elif page == "chat":
        chat.pack(fill="both", expand=True)

    elif page == "optimizer":
        optimizer.pack(fill="both", expand=True)

    elif page == "largefiles":
        large_files.pack(fill="both", expand=True)

    else:
        placeholder.pack(fill="both", expand=True)

# -----------------------------
# Layout
# -----------------------------

main = ctk.CTkFrame(app)
main.pack(fill="both", expand=True)

sidebar = Sidebar(main, show_page)
sidebar.pack(side="left", fill="y")

content = ctk.CTkFrame(main)
content.pack(side="right", fill="both", expand=True)


dashboard = Dashboard(content)

chat = ChatPanel(content)

optimizer = Optimizer(content)

large_files = LargeFiles(content)


placeholder = ctk.CTkLabel(
    content,
    text="🚧 Coming Soon",
    font=("Segoe UI", 28, "bold")
)

dashboard.pack(fill="both", expand=True)

app.mainloop()