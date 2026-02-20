

from app.speech.live_speech_to_text import LiveSpeechRecognizer
from app.speech.multilingual_tts import MultilingualTTS
import threading
import logging

logger = logging.getLogger(__name__)

class VoiceAgent:
    def __init__(self, orchestrator=None):
        self.listener = LiveSpeechRecognizer()
        self.speaker = MultilingualTTS()
        self._orchestrator = orchestrator
    
    @property
    def orchestrator(self):
        if self._orchestrator is None:
            from app.core.container import orchestrator as global_orchestrator
            self._orchestrator = global_orchestrator
        return self._orchestrator
    
    def handle_voice(self):
        try:
            text, lang = self.listener.listen_once()
            
            if not text:
                self._speak_async("I could not hear you clearly.", "en")
                return {"error": "No speech detected"}
            
            result = self.orchestrator.process({"text": text})
            response_text = result.get("summary", "I processed your request.")
            self._speak_async(response_text, lang)
            
            return result
            
        except Exception as e:
            logger.error(f"Voice handling error: {e}")
            return {"error": str(e)}
    
    def _speak_async(self, text, lang):
        try:
            threading.Thread(
                target=self.speaker.speak,
                args=(text, lang),
                daemon=True
            ).start()
        except Exception as e:
            logger.error(f"TTS error: {e}")