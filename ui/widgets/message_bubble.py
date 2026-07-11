import customtkinter as ctk
from datetime import datetime

from services.theme_manager import theme


class MessageBubble(ctk.CTkFrame):

    def __init__(self, master, text, sender="ai"):

        super().__init__(
            master,
            fg_color="transparent"
        )

        self.text = text
        self.sender = sender

        if sender == "user":
            bubble_color = theme.get("bubble_user")
            title = "👤 You"
            anchor = "e"
        else:
            bubble_color = theme.get("bubble_ai")
            title = "🤖 KriAI"
            anchor = "w"

        self.bubble = ctk.CTkFrame(
            self,
            fg_color=bubble_color,
            corner_radius=theme.get("radius")
        )

        self.bubble.pack(
            anchor=anchor,
            padx=10,
            pady=6
        )

        header = ctk.CTkFrame(
            self.bubble,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=12,
            pady=(10, 0)
        )

        ctk.CTkLabel(
            header,
            text=title,
            font=("Segoe UI", 12, "bold"),
            text_color=theme.get("text")
        ).pack(
            side="left"
        )

        self.time_label = ctk.CTkLabel(
            header,
            text=datetime.now().strftime("%I:%M %p"),
            font=("Segoe UI", 11),
            text_color=theme.get("text_secondary")
        )

        self.time_label.pack(
            side="right"
        )

        self.message = ctk.CTkLabel(
            self.bubble,
            text=text,
            wraplength=560,
            justify="left",
            font=("Segoe UI", 15),
            text_color=theme.get("text")
        )

        self.message.pack(
            anchor="w",
            padx=12,
            pady=(6, 10)
        )

        footer = ctk.CTkFrame(
            self.bubble,
            fg_color="transparent"
        )

        footer.pack(
            fill="x",
            padx=12,
            pady=(0, 8)
        )

        ctk.CTkButton(
            footer,
            text="📋 Copy",
            width=70,
            height=26,
            command=self.copy_text
        ).pack(
            side="right"
        )

    def set_text(self, text):

        self.text = text

        self.message.configure(
            text=text
        )

        self.update_idletasks()

    def get_text(self):

        return self.text

    def copy_text(self):

        self.clipboard_clear()

        self.clipboard_append(
            self.text
        )