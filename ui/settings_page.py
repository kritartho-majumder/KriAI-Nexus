import customtkinter as ctk

from config import VERSION
from services.settings_manager import settings


class SettingsPage(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        title = ctk.CTkLabel(
            self,
            text="⚙️ Settings",
            font=("Segoe UI", 28, "bold")
        )

        title.pack(
            pady=20
        )

        self.voice = ctk.CTkSwitch(
            self,
            text="Enable Voice",
            command=self.save_settings
        )

        self.voice.pack(
            anchor="w",
            padx=40,
            pady=8
        )

        self.memory = ctk.CTkSwitch(
            self,
            text="Enable Memory",
            command=self.save_settings
        )

        self.memory.pack(
            anchor="w",
            padx=40,
            pady=8
        )

        self.internet = ctk.CTkSwitch(
            self,
            text="Enable Internet",
            command=self.save_settings
        )

        self.internet.pack(
            anchor="w",
            padx=40,
            pady=8
        )

        self.vision = ctk.CTkSwitch(
            self,
            text="Enable Vision",
            command=self.save_settings
        )

        self.vision.pack(
            anchor="w",
            padx=40,
            pady=8
        )

        self.streaming = ctk.CTkSwitch(
            self,
            text="Enable Streaming",
            command=self.save_settings
        )

        self.streaming.pack(
            anchor="w",
            padx=40,
            pady=8
        )

        model_label = ctk.CTkLabel(
            self,
            text="Chat Model"
        )

        model_label.pack(
            anchor="w",
            padx=40,
            pady=(25,5)
        )

        self.model = ctk.CTkComboBox(
            self,
            values=[
                "openai/gpt-oss-20b:free",
                "openai/gpt-oss-120b:free",
                "qwen/qwen3-coder:free",
                "google/gemma-4-31b-it:free",
                "meta-llama/llama-3.3-70b-instruct:free"
            ],
            command=self.model_changed,
            width=350
        )

        self.model.pack(
            anchor="w",
            padx=40
        )

        self.load_settings()

        about = ctk.CTkFrame(self)

        about.pack(
            fill="x",
            padx=30,
            pady=40
        )

        ctk.CTkLabel(
            about,
            text="🧠 KriAI Nexus",
            font=("Segoe UI",18,"bold")
        ).pack(
            pady=(15,5)
        )

        ctk.CTkLabel(
            about,
            text=f"Version {VERSION}"
        ).pack()

        ctk.CTkLabel(
            about,
            text="Developed by"
        ).pack(
            pady=(12,0)
        )

        ctk.CTkLabel(
            about,
            text="Kritartho Majumder Raktim",
            font=("Segoe UI",16,"bold")
        ).pack()

        ctk.CTkLabel(
            about,
            text="© 2026 All Rights Reserved."
        ).pack(
            pady=(10,15)
        )

    def load_settings(self):

        if settings.get("voice"):
            self.voice.select()

        if settings.get("memory"):
            self.memory.select()

        if settings.get("internet"):
            self.internet.select()

        if settings.get("vision"):
            self.vision.select()

        if settings.get("streaming"):
            self.streaming.select()

        self.model.set(
            settings.get("chat_model")
        )

    def save_settings(self):

        settings.set(
            "voice",
            bool(self.voice.get())
        )

        settings.set(
            "memory",
            bool(self.memory.get())
        )

        settings.set(
            "internet",
            bool(self.internet.get())
        )

        settings.set(
            "vision",
            bool(self.vision.get())
        )

        settings.set(
            "streaming",
            bool(self.streaming.get())
        )

    def model_changed(self, value):

        settings.set(
            "chat_model",
            value
        )