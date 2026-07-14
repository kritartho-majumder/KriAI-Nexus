import customtkinter as ctk


class Sidebar(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, width=220, corner_radius=0)

        self.master = master

        self.pack_propagate(False)

        title = ctk.CTkLabel(
            self,
            text="🤖 KriAI Nexus",
            font=("Segoe UI", 22, "bold")
        )
        title.pack(pady=(25, 30))

        buttons = [
            ("🏠 Dashboard", self.master.show_dashboard),
            ("💬 AI Chat", self.master.show_chat),
            ("🧮 Math", None),
            ("💻 Coding", None),
            ("📄 PDF AI", None),
            ("🖼 Vision AI", None),
            ("📜 History", None),
            ("⚙ Settings", self.master.show_settings),
        ]

        for text, command in buttons:

            btn = ctk.CTkButton(
                self,
                text=text,
                height=42,
                font=("Segoe UI", 15),
                command=command
            )

            btn.pack(fill="x", padx=12, pady=6)