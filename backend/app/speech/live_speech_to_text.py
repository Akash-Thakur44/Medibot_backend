import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
import queue

from sqlalchemy import text

class LiveSpeechRecognizer:
    def __init__(self, model_size="small"):
        self.model = WhisperModel(
            model_size,
            device="cpu",
            compute_type="int8"
        )
        self.audio_queue = queue.Queue()
        self.samplerate = 16000

    def _callback(self, indata, frames, time, status):
        if status:
            print(status)
        self.audio_queue.put(indata.copy())

    def listen_once(self, duration=5):
        print("🎤 Listening...")
        audio = []

        with sd.InputStream(
            samplerate=self.samplerate,
            channels=1,
            callback=self._callback,
            blocksize=1024
        ):
            for _ in range(int(self.samplerate / 1024 * duration)):
                try:
                    audio.append(self.audio_queue.get(timeout=1))
                except queue.Empty:
                    break
        if not audio:
            return "", "en"

        audio_np = np.concatenate(audio).flatten()

        segments, info = self.model.transcribe(
            audio_np
        )

        text = " ".join([seg.text for seg in segments]).strip()
        language = info.language
        def detect_language_from_script(text: str, fallback: str):
            for ch in text:
                # Bengali Unicode block
                if "\u0980" <= ch <= "\u09FF":
                    return "bn"
                # Devanagari (Hindi)
                if "\u0900" <= ch <= "\u097F":
                    return "hi"
            return fallback

        language = detect_language_from_script(text, language)
        return text, language

