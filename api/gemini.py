# backend/api/gemini.py
from fastapi import APIRouter
from pydantic import BaseModel
from _common import log_call

router = APIRouter()


class ImagePayload(BaseModel):
    prompt: str
    aspect_ratio: str = "1:1"  # 1:1 | 9:16 | 16:9 | 4:5


@router.post("/generate-image")
def generate_image(payload: ImagePayload):
    """Génère une image via Gemini Imagen (stub)."""
    log_call("gemini.generate_image", payload.model_dump())
    return {"status": "stub", "image_url": None,
            "note": "Brancher Google AI (Imagen) : voir GEMINI_API_KEY dans .env"}
