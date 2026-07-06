# backend/api/ideogram.py
# Router non monté par défaut dans main.py (outil image appelé hors ligne).
# Pour l'activer : ajouter `from api import ideogram` et include_router dans main.py.
from fastapi import APIRouter
from pydantic import BaseModel
from _common import log_call

router = APIRouter()


class ImagePayload(BaseModel):
    prompt: str
    aspect_ratio: str = "1:1"


@router.post("/generate-image")
def generate_image(payload: ImagePayload):
    """Génère une image via Ideogram (stub)."""
    log_call("ideogram.generate_image", payload.model_dump())
    return {"status": "stub", "image_url": None,
            "note": "Brancher Ideogram API : voir IDEOGRAM_API_KEY dans .env"}
