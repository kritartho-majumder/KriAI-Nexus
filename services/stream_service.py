import os
import json
import requests

from dotenv import load_dotenv

from config import (
    MAX_TOKENS,
    TEMPERATURE
)

from services.model_manager import model_manager
from services.chat_service import build_messages

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")


class StreamService:

    def __init__(self):
        self.url = "https://openrouter.ai/api/v1/chat/completions"
        self.stop_requested = False

    def headers(self):
        return {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "KriAI Nexus"
        }

    def payload(
        self,
        message,
        file_name="",
        file_content=""
    ):
        return {
            "model": model_manager.get_model("chat"),
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS,
            "stream": True,
            "messages": build_messages(
                message,
                file_name,
                file_content
            )
        }

    def stop(self):
        """
        Request the current stream to stop.
        """
        self.stop_requested = True

    def reset(self):
        """
        Reset stop flag before starting a new request.
        """
        self.stop_requested = False

    def stream(
        self,
        message,
        file_name="",
        file_content=""
    ):

        self.reset()

        response = None

        try:

            response = requests.post(
                self.url,
                headers=self.headers(),
                json=self.payload(
                    message,
                    file_name,
                    file_content
                ),
                stream=True,
                timeout=120
            )

            if response.status_code != 200:
                response.raise_for_status()

            for line in response.iter_lines():

                if self.stop_requested:
                    break

                if not line:
                    continue

                line = line.decode("utf-8")

                if not line.startswith("data: "):
                    continue

                data = line[6:]

                if data == "[DONE]":
                    break

                try:

                    obj = json.loads(data)

                    delta = (
                        obj["choices"][0]
                        .get("delta", {})
                        .get("content", "")
                    )

                    if delta:
                        yield delta

                except Exception:
                    continue

        finally:

            self.stop_requested = False

            if response is not None:
                try:
                    response.close()
                except Exception:
                    pass