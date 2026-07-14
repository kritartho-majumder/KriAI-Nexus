import json
import os


SETTINGS_FILE = "settings.json"


DEFAULT_SETTINGS = {
    "theme": "dark",
    "voice": True,
    "memory": True,
    "internet": False,
    "vision": True,
    "streaming": False,

    "chat_model": "openai/gpt-oss-20b:free",
    "reasoning_model": "openai/gpt-oss-120b:free",
    "coding_model": "qwen/qwen3-coder:free",
    "vision_model": "google/gemma-4-31b-it:free",

    "temperature": 0.7,
    "max_tokens": 300,
    "max_history": 8
}


class SettingsManager:

    def __init__(self):

        self.settings = DEFAULT_SETTINGS.copy()

        self.load()

    def load(self):

        if not os.path.exists(SETTINGS_FILE):

            self.save()

            return

        try:

            with open(
                SETTINGS_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            self.settings.update(data)

        except Exception:

            self.save()

    def save(self):

        with open(
            SETTINGS_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.settings,
                file,
                indent=4
            )

    def get(self, key):

        return self.settings.get(key)

    def set(self, key, value):

        self.settings[key] = value

        self.save()


settings = SettingsManager()