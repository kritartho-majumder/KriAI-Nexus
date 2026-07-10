import pyttsx3


engine = pyttsx3.init()


voices = engine.getProperty("voices")


print("TOTAL VOICES:", len(voices))


for i in range(len(voices)):

    print("----------------")
    print("INDEX:", i)
    print("NAME:", voices[i].name)
    print("ID:", voices[i].id)