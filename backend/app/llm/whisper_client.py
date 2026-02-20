# backend/app/llm/whisper_client.py

from faster_whisper import WhisperModel
import torch
import logging

logger = logging.getLogger(__name__)


class WhisperClient:
    def __init__(self, model_size="small"):
        device = "cuda" if torch.cuda.is_available() else "cpu"
        compute_type = "float16" if device == "cuda" else "int8"

        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type
        )

    # ------------------ this is updated ------------------
    def transcribe(self, audio_path: str) -> str:
        """
        Transcribe audio file to text
        Supports both file path and numpy array
        """
        try:
            if isinstance(audio_path, str):
                # It's a file path
                segments, _ = self.model.transcribe(audio_path)
            else:
                # It's numpy array (for live recording)
                segments, _ = self.model.transcribe(audio_path)
            
            text = " ".join(segment.text for segment in segments)
            return text.strip()
            
        except Exception as e:
            logger.error(f"Whisper transcription error: {e}")
            return ""
    # ----------------------------------------------------------------------------