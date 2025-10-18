from fastapi import APIRouter

router = APIRouter()


@router.post("/", tags=["translate"])
async def translate_text(text: str, target_language: str):
    """
    A simple translation endpoint that simulates text translation.
    """
    # Simulated translation logic (for demonstration purposes)
    translated_text = f"{text} (translated to {target_language})"
    return {
        "original_text": text,
        "translated_text": translated_text,
        "target_language": target_language,
    }
