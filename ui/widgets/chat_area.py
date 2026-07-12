import customtkinter as ctk

from ui.widgets.message_bubble import MessageBubble


class ChatArea(ctk.CTkScrollableFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color="transparent",
            corner_radius=0
        )

        self.messages = []

    def add_message(
        self,
        text,
        sender="ai"
    ):

        bubble = MessageBubble(
            self,
            text=text,
            sender=sender
        )

        bubble.pack(
            fill="x",
            padx=10,
            pady=6
        )

        self.messages.append(
            bubble
        )

        self.after(
            10,
            self.scroll_to_bottom
        )

        return bubble

    def update_last_message(
        self,
        text
    ):

        if not self.messages:
            return

        bubble = self.messages[-1]

        bubble.set_text(
            text
        )

        self.after(
            1,
            self.scroll_to_bottom
        )

    def last_message(self):

        if self.messages:
            return self.messages[-1]

        return None

    def clear(self):

        for widget in self.winfo_children():
            widget.destroy()

        self.messages.clear()

    def scroll_to_bottom(self):

        self.update_idletasks()

        try:

            self._parent_canvas.yview_moveto(
                1.0
            )

        except Exception:

            pass