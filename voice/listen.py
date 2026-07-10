import speech_recognition as sr


def listen():

    recognizer = sr.Recognizer()


    with sr.Microphone() as source:

        print("🎤 KriAI is listening...")

        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )


        audio = recognizer.listen(source)



    # Try Bangla first

    try:

        text = recognizer.recognize_google(
            audio,
            language="bn-BD"
        )

        print("👤 You:", text)

        return text


    except:

        pass



    # Try English/Banglish

    try:

        text = recognizer.recognize_google(
            audio,
            language="en-US"
        )


        print("👤 You:", text)

        return text



    except:

        return ""