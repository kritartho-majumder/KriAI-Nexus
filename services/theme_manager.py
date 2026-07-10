import json
import os

from services.settings_manager import settings


class ThemeManager:

    def __init__(self):

        self.theme = {}

        self.load()

    def load(self):

        theme_name = settings.get("theme") or "dark"

        path = os.path.join(
            "assets",
            "themes",
            f"{theme_name}.json"
        )

        try:

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as file:

                self.theme = json.load(file)

        except Exception:

            self.theme = {
                "background": "#181818",
                "sidebar": "#202123",
                "surface": "#242424",
                "bubble_ai": "#2F3136",
                "bubble_user": "#2563EB",
                "accent": "#4F8CFF",
                "text": "#FFFFFF",
                "text_secondary": "#CFCFCF",
                "border": "#3B3B3B",
                "success": "#22C55E",
                "warning": "#F59E0B",
                "danger": "#EF4444",
                "radius": 18
            }

    def get(self, key):

        return self.theme.get(key)


theme = ThemeManager()