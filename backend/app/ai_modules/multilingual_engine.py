# backend/app/ai_modules/multilingual_engine.py
""""""
from app.utils.language_detector import LanguageDetector
from app.llm.translation_client import TranslationClient


class MultilingualEngine:
    def __init__(self):
        self.detector = LanguageDetector()
        self.translator = TranslationClient()

    def preprocess(self, text: str):
        lang = self.detector.detect_language(text)

        if lang == "en":
            return text, "en"

        translated = self.translator.translate(
            text=text,
            source_lang=lang,
            target_lang="en"
        )

        return translated, lang

    def postprocess(self, text: str, target_lang: str):
        if target_lang == "en":
            return text

        return self.translator.translate(
            text=text,
            source_lang="en",
            target_lang=target_lang
        )
