# backend/api/youtube.py
from fastapi import APIRouter
from pydantic import BaseModel
from _common import log_call

router = APIRouter()


class VideoPayload(BaseModel):
    title: str
    description: str | None = None
    video_url: str | None = None


@router.post("/upload")
def upload_video(payload: VideoPayload):
    """Publie une vidéo YouTube (stub)."""
    log_call("youtube.upload", payload.model_dump())
    return {"status": "stub", "video_id": "stub-youtube-001"}


@router.get("/analytics/{video_id}")
def get_video_analytics(video_id: str):
    log_call("youtube.analytics", {"video_id": video_id})
    return {"video_id": video_id, "views": None, "watch_time": None,
            "note": "Données réelles après intégration YouTube Data API"}
