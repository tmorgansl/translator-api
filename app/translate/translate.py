from fastapi import APIRouter
from .domain_types import TranslationRequest, TranslationResponse

router = APIRouter()


@router.post("/", response_model=TranslationResponse, tags=["translate"])
async def translate_text(
    translation_request: TranslationRequest,
) -> TranslationResponse:
    """
    A simple translation endpoint that simulates text translation.
    """
    return TranslationResponse(
        original_text=translation_request.text,
        translated_text=translation_request.text,
        target_language_code=translation_request.target_language_code,
    )
