# backend/api/linkedin.py
from fastapi import APIRouter
from pydantic import BaseModel
from _common import get_env, log_call

router = APIRouter()


class PostPayload(BaseModel):
    text: str
    media_url: str | None = None


@router.post("/publish")
def publish_post(payload: PostPayload):
    """Publie un post sur LinkedIn (stub pour développement)."""
    log_call("linkedin.publish", payload.model_dump())

    # TODO: intégration réelle LinkedIn API
    # access_token = get_env("LINKEDIN_ACCESS_TOKEN")
    # response = httpx.post(
    #     "https://api.linkedin.com/v2/ugcPosts",
    #     headers={"Authorization": f"Bearer {access_token}"},
    #     json={...},
    # )

    return {
        "status": "stub",
        "message": "Post enregistré côté dashboard, publication réelle en attente",
        "post_id": "stub-linkedin-001",
    }


@router.get("/analytics/{post_id}")
def get_post_analytics(post_id: str):
    """Récupère les analytics d'un post publié."""
    log_call("linkedin.analytics", {"post_id": post_id})

    # TODO: intégration réelle
    return {
        "post_id": post_id,
        "impressions": None,
        "engagements": None,
        "note": "Données réelles disponibles après intégration LinkedIn API",
    }
