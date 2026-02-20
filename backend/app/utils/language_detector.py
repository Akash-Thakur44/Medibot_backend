# backend/app/utils/language_detector.py

from langdetect import detect


class LanguageDetector:
    def detect_language(self, text: str) -> str:
        """
        Returns ISO language code:
        en, hi, bn
        """
        try:
            lang = detect(text)
        except:
            lang = "en"

        if lang not in ["en", "hi", "bn"]:
            return "en"

        return lang
