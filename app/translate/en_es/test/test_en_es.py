import logging
import pytest

from app.translate.en_es import EnglishToSpanishTranslator
from app.translate.domain_types import TranslationRequest, LanguageCode


@pytest.mark.asyncio
async def test__en_es_translator__logs_warning_with_truncation(caplog):
    """
    Integration test that uses the real Marian model/tokenizer.
    It reduces the translator's max output token budget to force the truncation
    warning for a long input and asserts the warning is emitted.
    """
    caplog.set_level(logging.WARNING)

    # Instantiate the real translator (will load the tokenizer + model)
    translator = EnglishToSpanishTranslator(max_output_tokens=5)

    long_text = "This is a long input sentence intended to force the translator to produce enough tokens to reach the truncation threshold."

    request = TranslationRequest(
        text=long_text,
        source_language_code=LanguageCode.EN,
        target_language_code=LanguageCode.ES,
    )

    with caplog.at_level(logging.WARNING):
        resp = await translator.translate(request)

    assert isinstance(resp.translated_text, str)
    assert any("truncate" in record.getMessage().lower() for record in caplog.records)
