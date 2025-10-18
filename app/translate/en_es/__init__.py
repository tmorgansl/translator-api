from ..domain_types import TranslationRequest, TranslationResponse, Translator


class EnglishToSpanishTranslator(Translator):
    async def translate(self, request: TranslationRequest) -> TranslationResponse:
        """
        A simple English to Spanish translator implementation.
        """
        translated_text = f"Translated '{request.text}' to Spanish."
        return TranslationResponse(
            original_text=request.text,
            translated_text=translated_text,
            target_language_code=request.target_language_code,
        )
