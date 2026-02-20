import pyttsx3

class LiveSpeaker:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 200)

    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()
