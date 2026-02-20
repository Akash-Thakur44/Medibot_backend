# backend/app/speech/text_to_speech.py

import pyttsx3
import uuid
import os


LANGUAGE_VOICES = {
    "en": None,        # default
    "hi": "hindi",
    "bn": "bengali"
}


class TextToSpeech:
    def __init__(self):
        self.engine = pyttsx3.init()

    def set_voice(self, language_code: str):
        for voice in self.engine.getProperty("voices"):
            if LANGUAGE_VOICES.get(language_code, "").lower() in voice.name.lower():
                self.engine.setProperty("voice", voice.id)
                return

    def synthesize(self, text: str, language_code="en", output_dir="audio_outputs"):
        os.makedirs(output_dir, exist_ok=True)
        filename = f"{uuid.uuid4()}.wav"
        path = os.path.join(output_dir, filename)

        self.set_voice(language_code)
        self.engine.save_to_file(text, path)
        self.engine.runAndWait()

        return path

