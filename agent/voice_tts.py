import pyttsx3

def speak_with_pyttsx3(text: str):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
