

import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import logging

logger = logging.getLogger(__name__)

class TranslationClient:
    def __init__(self):
        self.model_name = "facebook/nllb-200-distilled-600M"
        self._tokenizer = None
        self._model = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        
        self.lang_map = {
            "en": "eng_Latn",
            "hi": "hin_Deva",
            "bn": "ben_Beng",
            "es": "spa_Latn",
            "fr": "fra_Latn",
            "de": "deu_Latn",
        }
    
    @property
    def tokenizer(self):
        if self._tokenizer is None:
            logger.info(f"Loading tokenizer: {self.model_name}")
            self._tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        return self._tokenizer
    
    @property
    def model(self):
        if self._model is None:
            logger.info(f"Loading model: {self.model_name} on {self.device}")
            self._model = AutoModelForSeq2SeqLM.from_pretrained(
                self.model_name,
                torch_dtype=torch.float32,
                low_cpu_mem_usage=True
            )
            self._model.to(self.device)
            self._model.eval()
        return self._model
    
    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        try:
            src_code = self.lang_map.get(source_lang[:2], "eng_Latn")
            tgt_code = self.lang_map.get(target_lang[:2], "eng_Latn")
            
            self.tokenizer.src_lang = src_code
            
            inputs = self.tokenizer(
                text,
                return_tensors="pt",
                truncation=True,
                max_length=512
            ).to(self.device)
            
            forced_bos_token_id = self.tokenizer.convert_tokens_to_ids(tgt_code)
            
            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    forced_bos_token_id=forced_bos_token_id,
                    max_new_tokens=200,
                    num_beams=4,
                    early_stopping=True
                )
            
            return self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
        except Exception as e:
            logger.error(f"Translation error: {e}")
            return text