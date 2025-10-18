from pydantic import BaseModel, ConfigDict
from enum import Enum
from functools import cached_property
from typing import Protocol


class LanguageCode(str, Enum):
    EN = "en"
    ES = "es"


class ModelKey(BaseModel):
    """
    The key used to identify which translation model to use.
    """

    source_language_code: LanguageCode
    target_language_code: LanguageCode

    model_config = ConfigDict(frozen=True)


class TranslationRequest(BaseModel):
    text: str
    source_language_code: LanguageCode
    target_language_code: LanguageCode

    @cached_property
    def model_key(self) -> ModelKey:
        """
        Cached property that returns the ModelKey derived from this request.
        """
        return ModelKey(
            source_language_code=self.source_language_code,
            target_language_code=self.target_language_code,
        )


class TranslationResponse(BaseModel):
    original_text: str
    translated_text: str
    target_language_code: LanguageCode


class Translator(Protocol):
    """
    A protocol that all translators must implement.
    """

    async def translate(self, request: TranslationRequest) -> TranslationResponse:
        raise NotImplementedError()
