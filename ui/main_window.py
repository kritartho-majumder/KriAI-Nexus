import customtkinter as ctk

from ui.sidebar import Sidebar
from ui.dashboard import Dashboard
from ui.chat_page import ChatPage
from ui.settings_page import SettingsPage

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("KriAI Nexus")
        self.geometry("1200x700")

        # Sidebar
        self.sidebar = Sidebar(self)
        self.sidebar.pack(side="left", fill="y")

        # Content Area
        self.container = ctk.CTkFrame(self)
        self.container.pack(side="right", fill="both", expand=True)

        self.current_page = None

        self.show_dashboard()

    def clear_page(self):
        if self.current_page is not None:
            self.current_page.destroy()

    def show_dashboard(self):
        self.clear_page()
        self.current_page = Dashboard(self.container)
        self.current_page.pack(fill="both", expand=True)

    def show_chat(self):
        self.clear_page()
        self.current_page = ChatPage(self.container)
        self.current_page.pack(fill="both", expand=True)

    def show_settings(self):
        self.clear_page()
        self.current_page = SettingsPage(self.container)
        self.current_page.pack(fill="both", expand=True)


if __name__ == "__main__":
    app = App()
    app.mainloop()