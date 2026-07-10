from database.memory import get_memory, save_memory

from services.prompt_manager import SYSTEM_PROMPT
from config import MAX_HISTORY


def build_messages(
    user_message,
    file_name="",
    file_content=""
):

    messages = [

        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }

    ]

    history = get_memory()

    history.reverse()

    history = history[:MAX_HISTORY]

    history.reverse()

    for user, ai in history:

        messages.append(
            {
                "role": "user",
                "content": user
            }
        )

        messages.append(
            {
                "role": "assistant",
                "content": ai
            }
        )

    if file_content:

        user_message = f"""
File Name:
{file_name}

File Content:
{file_content}

User Question:
{user_message}
"""

    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    return messages


def save_chat(
    user,
    ai
):

    save_memory(
        user,
        ai
    )