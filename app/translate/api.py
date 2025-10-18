from fastapi import APIRouter, Depends, HTTPException
from .domain_types import TranslationRequest, TranslationResponse, Translator
from .models import model_store

router = APIRouter()


def get_translator(
    translation_request: TranslationRequest,
) -> Translator:
    """
    Retrieve the translator for the given request
    """
    model_key = translation_request.model_key
    try:
        return model_store[model_key]
    except KeyError as e:
        raise HTTPException(
            status_code=422,
            detail=f"No translator found for the given model key. {model_key}",
        ) from e


@router.post("/", response_model=TranslationResponse, tags=["translate"])
async def translate_text(
    translation_request: TranslationRequest,
    translator: Translator = Depends(get_translator),
) -> TranslationResponse:
    """
    A simple translation endpoint that simulates text translation.
    """
    return await translator.translate(translation_request)
