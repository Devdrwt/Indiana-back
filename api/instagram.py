# backend/api/instagram.py
from fastapi import APIRouter
from pydantic import BaseModel
from _common import log_call

router = APIRouter()


class MediaPayload(BaseModel):
    caption: str
    media_url: str
    media_type: str = "IMAGE"  # IMAGE | REELS | STORIES


@router.post("/publish")
def publish_media(payload: MediaPayload):
    """Publie sur Instagram via Meta Graph API (stub)."""
    log_call("instagram.publish", payload.model_dump())
    return {"status": "stub", "media_id": "stub-instagram-001"}


@router.get("/analytics/{media_id}")
def get_media_analytics(media_id: str):
    log_call("instagram.analytics", {"media_id": media_id})
    return {"media_id": media_id, "reach": None, "likes": None,
            "note": "Données réelles après intégration Meta Graph API"}
