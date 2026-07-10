import customtkinter as ctk


class SplashScreen(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.pack(
            fill="both",
            expand=True
        )

        logo = ctk.CTkLabel(
            self,
            text="🧠",
            font=("Segoe UI Emoji", 70)
        )

        logo.pack(
            pady=(70, 10)
        )

        title = ctk.CTkLabel(
            self,
            text="KriAI Nexus",
            font=("Segoe UI", 34, "bold")
        )

        title.pack()

        subtitle = ctk.CTkLabel(
            self,
            text="Intelligent Desktop AI Assistant",
            font=("Segoe UI", 16)
        )

        subtitle.pack(
            pady=(5, 35)
        )

        ctk.CTkLabel(
            self,
            text="Developed by",
            font=("Segoe UI", 14)
        ).pack()

        ctk.CTkLabel(
            self,
            text="Kritartho Majumder Raktim",
            font=("Segoe UI", 18, "bold")
        ).pack(
            pady=(5, 30)
        )

        self.progress = ctk.CTkProgressBar(
            self,
            width=350
        )

        self.progress.pack()

        self.progress.set(0)

        self.loading = ctk.CTkLabel(
            self,
            text="Loading..."
        )

        self.loading.pack(
            pady=15
        )

        self.animate()

    def animate(self):

        value = self.progress.get()

        if value >= 1:

            return

        self.progress.set(
            value + 0.02
        )

        self.after(
            40,
            self.animate
        )