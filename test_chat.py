import customtkinter as ctk
from ui.chat import ChatPanel

ctk.set_appearance_mode("dark")

app = ctk.CTk()

app.geometry("900x700")

chat = ChatPanel(app)
chat.pack(fill="both", expand=True, padx=20, pady=20)

app.mainloop()