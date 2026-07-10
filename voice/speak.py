import edge_tts
import asyncio
import os


def select_voice(text):

    # Bengali script হলে Bengali voice

    if any(
        "\u0980" <= ch <= "\u09FF"
        for ch in text
    ):
        return "bn-BD-PradeepNeural"


    # English/Banglish হলে English voice

    return "en-US-GuyNeural"



async def generate_voice(text):

    voice = select_voice(text)


    communicate = edge_tts.Communicate(
        text,
        voice
    )


    await communicate.save(
        "voice/output.mp3"
    )



def speak(text):

    asyncio.run(
        generate_voice(text)
    )


    os.system(
        "start voice/output.mp3"
    )