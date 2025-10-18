from ..domain_types import TranslationRequest, TranslationResponse
from transformers import MarianMTModel, MarianTokenizer
import asyncio


class EnglishToSpanishTranslator:
    def __init__(self) -> None:
        self._model_name = "Helsinki-NLP/opus-mt-tc-big-en-es"
        self._tokenizer = MarianTokenizer.from_pretrained(self._model_name)
        self._model = MarianMTModel.from_pretrained(self._model_name)

    def _translate_text(self, text: str) -> str:
        translated_tensors = self._model.generate(
            **self._tokenizer([text], return_tensors="pt", padding=True)
        )
        translated_text = self._tokenizer.decode(
            translated_tensors[0], skip_special_tokens=True
        )
        return translated_text

    async def translate(self, request: TranslationRequest) -> TranslationResponse:
        """
        A simple English to Spanish translator implementation.
        """

        loop = asyncio.get_running_loop()

        translated_text = await loop.run_in_executor(
            None, self._translate_text, request.text
        )

        return TranslationResponse(
            original_text=request.text,
            translated_text=translated_text,
            target_language_code=request.target_language_code,
        )
