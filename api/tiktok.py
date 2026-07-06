# backend/api/tiktok.py
from fastapi import APIRouter
from pydantic import BaseModel
from _common import log_call

router = APIRouter()


class VideoPayload(BaseModel):
    caption: str
    video_url: str


@router.post("/publish")
def publish_video(payload: VideoPayload):
    """Publie une vidéo TikTok (stub)."""
    log_call("tiktok.publish", payload.model_dump())
    return {"status": "stub", "video_id": "stub-tiktok-001"}


@router.get("/analytics/{video_id}")
def get_video_analytics(video_id: str):
    log_call("tiktok.analytics", {"video_id": video_id})
    return {"video_id": video_id, "views": None, "shares": None,
            "note": "Données réelles après intégration TikTok API"}
