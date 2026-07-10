import customtkinter as ctk

from ui.chat_page import ChatPage


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("KriAI Nexus")
        self.geometry("1200x700")


        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)


        # Sidebar

        self.sidebar = ctk.CTkFrame(
            self,
            width=220
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nswe"
        )


        logo = ctk.CTkLabel(
            self.sidebar,
            text="🤖 KriAI Nexus",
            font=("Segoe UI", 22, "bold")
        )

        logo.pack(
            pady=30
        )


        self.chat_button = ctk.CTkButton(
            self.sidebar,
            text="💬 AI Chat",
            command=self.show_chat
        )

        self.chat_button.pack(
            pady=10,
            padx=20
        )


        self.home_button = ctk.CTkButton(
            self.sidebar,
            text="🏠 Home"
        )

        self.home_button.pack(
            pady=10,
            padx=20
        )


        self.settings_button = ctk.CTkButton(
            self.sidebar,
            text="⚙ Settings"
        )

        self.settings_button.pack(
            pady=10,
            padx=20
        )


        # Main Area

        self.main_area = ctk.CTkFrame(
            self
        )

        self.main_area.grid(
            row=0,
            column=1,
            sticky="nswe",
            padx=10,
            pady=10
        )


        self.show_chat()



    def clear_page(self):

        for widget in self.main_area.winfo_children():
            widget.destroy()



    def show_chat(self):

        self.clear_page()

        chat = ChatPage(
            self.main_area
        )

        chat.pack(
            fill="both",
            expand=True
        )