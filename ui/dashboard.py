import customtkinter as ctk


class Dashboard(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        title = ctk.CTkLabel(
            self,
            text="🏠 Dashboard",
            font=("Segoe UI", 28, "bold")
        )
        title.pack(pady=(40, 10))

        subtitle = ctk.CTkLabel(
            self,
            text="Welcome to KriAI Nexus\n\nThink • Learn • Create",
            font=("Segoe UI", 18)
        )
        subtitle.pack()