import os
import requests

from dotenv import load_dotenv

from config import (
    MAX_TOKENS,
    TEMPERATURE
)

from services.model_manager import model_manager
from services.chat_service import (
    build_messages,
    save_chat
)

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")


def ask_ai(
    message,
    file_name="",
    file_content=""
):

    try:

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "KriAI Nexus"
        }

        payload = {

            "model": model_manager.get_model("chat"),

            "temperature": TEMPERATURE,

            "max_tokens": MAX_TOKENS,

            "messages": build_messages(
                message,
                file_name,
                file_content
            )

        }

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=60
        )

        result = response.json()

        if "choices" not in result:

            if "error" in result:

                return f"❌ {result['error']['message']}"

            return f"❌ Unknown Error:\n{result}"

        reply = result["choices"][0]["message"]["content"]

        save_chat(
            message,
            reply
        )

        return reply

    except requests.exceptions.Timeout:

        return "⏳ Request timed out."

    except Exception as e:

        return f"❌ System Error:\n{e}"