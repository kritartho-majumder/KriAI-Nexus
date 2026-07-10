import os
import base64
import requests

from dotenv import load_dotenv
from services.model_manager import model_manager

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")


def analyze_image(image_path, prompt):

    try:

        with open(image_path, "rb") as img:
            image_data = base64.b64encode(
                img.read()
            ).decode("utf-8")

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "KriAI Nexus"
        }

        data = {

            "model": model_manager.get_model("vision"),

            "messages": [
                {
                    "role": "user",
                    "content": [

                        {
                            "type": "text",
                            "text": prompt
                        },

                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{image_data}"
                            }
                        }

                    ]
                }
            ]
        }

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=data
        )

        result = response.json()

        if "choices" in result:
            return result["choices"][0]["message"]["content"]

        return str(result)

    except Exception as e:
        return str(e)