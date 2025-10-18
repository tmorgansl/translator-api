from ..domain_types import TranslationRequest, TranslationResponse
from transformers import MarianMTModel, MarianTokenizer


class EnglishToSpanishTranslator:
    def __init__(self) -> None:
        self._model_name = "Helsinki-NLP/opus-mt-tc-big-en-es"
        self._tokenizer = MarianTokenizer.from_pretrained(self._model_name)
        self._model = MarianMTModel.from_pretrained(self._model_name)

    async def translate(self, request: TranslationRequest) -> TranslationResponse:
        """
        A simple English to Spanish translator implementation.
        """

        translated_tensors = self._model.generate(
            **self._tokenizer([request.text], return_tensors="pt", padding=True)
        )
        translated_text = self._tokenizer.decode(
            translated_tensors[0], skip_special_tokens=True
        )

        return TranslationResponse(
            original_text=request.text,
            translated_text=translated_text,
            target_language_code=request.target_language_code,
        )
