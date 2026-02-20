# backend/app/core/ai_orchestrator.py

from app.ai_modules.symptom_analyzer import SymptomAnalyzer
from app.ai_modules.confidence_scoring import ConfidenceScorer
from app.ai_modules.multilingual_engine import MultilingualEngine
from app.ai_modules.voice_agent import VoiceAgent
from app.ai_modules.image_recognition import ImageRecognition
from collections import defaultdict
from app.core.red_flag_detector import RedFlagDetector
from app.core.risk_engine import RiskEngine
from app.core.report_generator import ReportGenerator
from app.rag.rag_pipeline import run_rag

# ------------------ this method add (file attachment)------------------
import time
import logging

logger = logging.getLogger(__name__)
# -----------------------------------------------------------------


class AIOrchestrator:
    def __init__(self):
        self.memory = defaultdict(list)  
        self.symptom_analyzer = SymptomAnalyzer()
        self.red_flag_detector = RedFlagDetector()
        self.risk_engine = RiskEngine()
        self.confidence_scorer = ConfidenceScorer()
        self.report_generator = ReportGenerator()
        self.multilingual_engine = MultilingualEngine()
        self.voice_agent = VoiceAgent(self)
        self.image_recognition = ImageRecognition()


    # ------------------this method add (file attachment) ------------------
    def process_voice_audio(self, audio_path: str) -> dict:
        """
        Process voice audio file and return medical analysis
        """
        try:
            from app.speech.speech_to_text import SpeechToText
            stt = SpeechToText()
            transcribed_text = stt.convert_file(audio_path)
            
            if not transcribed_text:
                return {
                    "error": "No speech detected",
                    "summary": "I could not hear you clearly. Please try again.",
                    "language": "en"
                }
            
            payload = {
                "text": transcribed_text,
                "session_id": f"voice_{int(time.time())}"
            }
            
            # Reuse existing process method
            result = self.process(payload)
            
            # Add transcription to result
            result["transcribed_text"] = transcribed_text
            result["input_type"] = "voice"
            
            return result
            
        except Exception as e:
            logger.error(f"Voice processing error: {e}")
            return {
                "error": str(e),
                "summary": "Sorry, I encountered an error processing your voice.",
                "language": "en"
            }
    # --------------------------------------------------------------------------------------


    # ------------------ this method add (file attachment) ------------------
    def process_file(self, file_path: str, file_type: str, session_id: str) -> dict:
        """
        Process uploaded file based on type
        """
        try:
            if file_type == 'image':
                # Process as image
                return self.image_recognition.analyze(file_path)
                
            elif file_type == 'text':
                # Read text file
                with open(file_path, 'r', encoding='utf-8') as f:
                    text = f.read()
                return self.process({"text": text, "session_id": session_id})
                
            elif file_type in ['pdf', 'document']:
                # You can add document parsing logic here
                return {
                    "summary": "Document processing is under development.",
                    "file_type": file_type,
                    "note": "This feature will be available soon."
                }
                
            else:
                return {
                    "error": f"Unsupported file type: {file_type}",
                    "summary": f"Cannot process {file_type} files yet."
                }
                
        except Exception as e:
            logger.error(f"File processing error: {e}")
            return {"error": str(e), "summary": "Error processing file."}
    # --------------------------------------------------------------------------------------


    def process(self, payload: dict):
        
        # ---- LIVE VOICE ----
        if payload.get("input_type") == "voice":
            return self.voice_agent.handle_voice()
        
        # ---------- IMAGE ----------
        image_report = None
        image_path = payload.get("image_path")

        if image_path:
            image_report = self.image_recognition.analyze(image_path)
        # ---------- TEXT ----------
        raw_text = payload.get("text")
        if not raw_text:
            return {"error": "No input provided"}

        processed_text, original_lang = self.multilingual_engine.preprocess(raw_text)

        symptom_data = self.symptom_analyzer.analyze(processed_text)
        symptoms = symptom_data["symptoms"]

        red_flags = self.red_flag_detector.detect(symptoms)

        risk_level = self.risk_engine.calculate_risk(
            symptom_count=len(symptoms),
            red_flags=red_flags
        )

        session_id = payload.get("session_id", "default")

        history = self.memory[session_id]

        contextual_query = "\n".join(history + [processed_text])

        rag_response = run_rag(contextual_query)

        # store memory
        self.memory[session_id].append(processed_text)
        self.memory[session_id].append(rag_response["answer"])


        confidence = self.confidence_scorer.score(
            symptom_count=len(symptoms),
            rag_used=True
        )

        report = self.report_generator.generate(
            symptoms=symptoms,
            risk_level=risk_level,
            red_flags=red_flags,
            medical_answer=rag_response["answer"],
            confidence=confidence
        )

        if image_report:
            report["image_analysis"] = image_report

        report["summary"] = self.multilingual_engine.postprocess(
            report["summary"], original_lang
        )
        report["language"] = original_lang

        return report