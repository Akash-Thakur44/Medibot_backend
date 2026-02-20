# backend/app/speech/speech_to_text.py

import tempfile
from app.llm.whisper_client import WhisperClient
import logging

logger = logging.getLogger(__name__)


class SpeechToText:
    def __init__(self):
        self.client = WhisperClient(model_size="small")

    def convert_bytes(self, audio_bytes: bytes) -> str:
        # Write temp WAV (faster-whisper needs a file)
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=True) as tmp:
            tmp.write(audio_bytes)
            tmp.flush()
            return self.client.transcribe(tmp.name)
    
    # ------------------ this method add------------------
    def convert_file(self, audio_path: str) -> str:
        """
        Convert audio file to text
        Directly use file path without creating new temp file
        """
        try:
            # Directly transcribe the file
            text = self.client.transcribe(audio_path)
            return text.strip() if text else ""
        except Exception as e:
            logger.error(f"Error converting audio file {audio_path}: {e}")
            return ""
    # ---------------------------------------------------------