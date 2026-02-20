import os
import tempfile
import soundfile as sf
import sounddevice as sd
import edge_tts
import asyncio
import threading


class MultilingualTTS:
    def __init__(self):
        self.voice_map = {
            "hi": "hi-IN-SwaraNeural",
            "bn": "bn-IN-BashkarNeural",
            "en": "en-IN-PrabhatNeural", 
        }

        self.lang_normalization = {
            "ur": "hi",   # Urdu → Hindi
            "mr": "hi",   # Marathi → Hindi
            "ne": "hi",   # Nepali → Hindi
        }

    def speak(self, text: str, language: str):
        language = language[:2]
        language = self.lang_normalization.get(language, language)

        voice = self.voice_map.get(language)
        if not voice:
            print(f"No TTS voice for language: {language}")
            return

        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        tmp.close()

        # Run Edge TTS safely in its own event loop
        self._run_async(self._edge_tts(text, voice, tmp.name))

        data, sr = sf.read(tmp.name, dtype="float32")
        sd.play(data, sr)
        sd.wait()

        os.remove(tmp.name)

    def _run_async(self, coro):
        def runner():
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            loop.run_until_complete(coro)
            loop.close()

        t = threading.Thread(target=runner, daemon=True)
        t.start()
        t.join()

    async def _edge_tts(self, text, voice, output_path):
        communicate = edge_tts.Communicate(
            text=text,
            voice=voice
        )
        await communicate.save(output_path)
