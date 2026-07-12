import customtkinter as ctk
from tkinter import filedialog

import threading
import os

from voice.listen import listen

from files.file_reader import get_file_text

from services.stream_service import StreamService
from services.history_service import history

from ui.widgets.chat_area import ChatArea
from ui.renderers.markdown_renderer import MarkdownRenderer


class ChatPage(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.file_name = ""
        self.file_content = ""

        self.stream = StreamService()

        self.full_reply = ""

        title = ctk.CTkLabel(
            self,
            text="💬 AI Chat",
            font=("Segoe UI", 28, "bold")
        )

        title.pack(
            pady=20
        )

        self.chat = ChatArea(self)

        self.chat.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 10)
        )

        messages = history.all_messages()

        if messages:

            for sender, message in messages:

                self.chat.add_message(
                    message,
                    sender
                )

        else:

            self.chat.add_message(
                "Welcome to KriAI Nexus!\n\nHow can I help you today?",
                "ai"
            )

        bottom = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        bottom.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

        self.entry = ctk.CTkEntry(
            bottom,
            placeholder_text="Ask anything..."
        )

        self.entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        self.entry.bind(
            "<Return>",
            self.enter_send
        )

        self.after(
            100,
            lambda: self.entry.focus_force()
        )

        self.upload_btn = ctk.CTkButton(
            bottom,
            text="📎 Upload",
            width=90,
            command=self.upload_file
        )

        self.upload_btn.pack(
            side="right",
            padx=5
        )

        self.voice_btn = ctk.CTkButton(
            bottom,
            text="🎤 Speak",
            width=90,
            command=self.voice_input
        )

        self.voice_btn.pack(
            side="right",
            padx=5
        )

        self.send_btn = ctk.CTkButton(
            bottom,
            text="Send",
            width=90,
            command=self.send_message
        )

        self.send_btn.pack(
            side="right",
            padx=5
        )

        self.chat.scroll_to_bottom()

    def upload_file(self):

        path = filedialog.askopenfilename(
            filetypes=[
                ("Supported Files", "*.txt *.pdf *.docx"),
                ("Text Files", "*.txt"),
                ("PDF Files", "*.pdf"),
                ("Word Files", "*.docx"),
                ("All Files", "*.*")
            ]
        )

        if not path:
            return

        self.file_name = os.path.basename(path)

        self.file_content = get_file_text(path)

        self.chat.add_message(
            f"📎 File Loaded\n\n{self.file_name}",
            "ai"
        )

    def enter_send(self, event):

        self.send_message()

    def send_message(self):

        message = self.entry.get().strip()

        if not message:
            return

        self.entry.delete(
            0,
            "end"
        )

        self.chat.add_message(
            message,
            "user"
        )

        history.save(
            "user",
            message
        )

        self.disable_controls()

        self.full_reply = ""

        self.thinking = self.chat.add_message(
            "Thinking...",
            "ai"
        )

        threading.Thread(
            target=self.ai_worker,
            args=(message,),
            daemon=True
        ).start()

        self.entry.focus_force()

    def voice_input(self):

        def run():

            text = listen()

            if text:

                self.after(
                    0,
                    lambda: self.entry.delete(
                        0,
                        "end"
                    )
                )

                self.after(
                    0,
                    lambda: self.entry.insert(
                        0,
                        text
                    )
                )

                self.after(
                    0,
                    self.send_message
                )

        threading.Thread(
            target=run,
            daemon=True
        ).start()

    def ai_worker(self, message):

        try:

            for chunk in self.stream.stream(
                message,
                self.file_name,
                self.file_content
            ):

                self.full_reply += chunk

                self.after(
                    0,
                    lambda txt=self.full_reply: self.update_stream(txt)
                )

        except Exception as e:

            self.full_reply = f"❌ Error\n\n{e}"

        self.after(
            0,
            self.finish_stream
        )

    def update_stream(self, text):

        try:

            self.thinking.set_text(text)

            self.chat.scroll_to_bottom()

        except Exception:

            pass

    def finish_stream(self):

        try:

            reply = MarkdownRenderer(
                self.full_reply
            ).render()

            self.thinking.set_text(
                reply
            )

            self.chat.scroll_to_bottom()

        except Exception:

            self.chat.add_message(
                self.full_reply,
                "ai"
            )

        history.save(
            "ai",
            self.full_reply
        )

        self.enable_controls()

        self.reset_uploaded_file()

        self.entry.focus_force()

    def clear_chat(self):

        history.clear()

        self.chat.clear()

        self.chat.add_message(
            "Welcome to KriAI Nexus!\n\nHow can I help you today?",
            "ai"
        )

    def reset_uploaded_file(self):

        self.file_name = ""
        self.file_content = ""

    def set_input(self, text):

        self.entry.delete(
            0,
            "end"
        )

        self.entry.insert(
            0,
            text
        )

        self.entry.focus_force()

    def enable_controls(self):

        self.send_btn.configure(
            state="normal"
        )

        self.upload_btn.configure(
            state="normal"
        )

        self.voice_btn.configure(
            state="normal"
        )

    def disable_controls(self):

        self.send_btn.configure(
            state="disabled"
        )

        self.upload_btn.configure(
            state="disabled"
        )

        self.voice_btn.configure(
            state="disabled"
        )