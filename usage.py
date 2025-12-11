import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


class TranslationService:
    def __init__(self, model_name="Helsinki-NLP/opus-mt-ru-en"):
        self.model_name = model_name
        self.device = "cpu"
        self.tokenizer = AutoTokenizer.from_pretrained("Helsinki-NLP/opus-mt-ru-en")
        self.model = AutoModelForSeq2SeqLM.from_pretrained("Helsinki-NLP/opus-mt-ru-en")
        self.model = self.model.to(self.device)

    def translate(self, text, source_lang="en", target_lang="de"):
        """Translate text with proper formatting"""
        input_text = f"translate {source_lang} to {target_lang}: {text}"
        inputs = self.tokenizer(input_text, return_tensors="pt", truncation=True)
        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        with torch.no_grad():
            outputs = self.model.generate(**inputs, max_length=128)

        translation = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

        # Clean up the output
        if f"translate {source_lang} to {target_lang}:" in translation:
            translation = translation.split(":", 1)[1].strip()

        return translation
