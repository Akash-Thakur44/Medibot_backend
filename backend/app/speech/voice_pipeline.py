# backend/app/speech/voice_pipeline.py

from app.speech.speech_to_text import SpeechToText
from app.speech.text_to_speech import TextToSpeech


class VoicePipeline:
    def __init__(self):
        self.stt = SpeechToText()
        self.tts = TextToSpeech()

    def process_live_audio(self, audio_bytes: bytes, ai_orchestrator):
        # Speech → Text
        text = self.stt.convert_bytes(audio_bytes)

        # Medical AI
        report = ai_orchestrator.process({"text": text})

        language = report.get("language", "en")

        # Text → Speech (same language)
        audio_path = self.tts.synthesize(
            report["summary"],
            language_code=language
        )

        return {
            "transcribed_text": text,
            "language": language,
            "report": report,
            "audio_response_path": audio_path
        }
