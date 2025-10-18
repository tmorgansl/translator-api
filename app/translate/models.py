from .domain_types import ModelKey, Translator, LanguageCode
from .en_es import EnglishToSpanishTranslator


# Very naive in-memory model store at the moment. Lots of ways we can improve this
# * Lazy loading translators (latency concerns though with this)
# * Use of dependency injection frameworks
# * Move out of globals so it can't be mutated
# For now, it'll do!

model_store: dict[ModelKey, Translator] = {}

en_es_translator_key = ModelKey(
    source_language_code=LanguageCode.EN, target_language_code=LanguageCode.ES
)

model_store[en_es_translator_key] = EnglishToSpanishTranslator()
