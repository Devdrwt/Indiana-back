# backend/api/canva.py
from fastapi import APIRouter
from pydantic import BaseModel
from _common import log_call

router = APIRouter()


class DesignPayload(BaseModel):
    template_id: str | None = None
    title: str
    elements: dict | None = None


@router.post("/create")
def create_design(payload: DesignPayload):
    """Crée un design Canva depuis un template (stub)."""
    log_call("canva.create", payload.model_dump())
    return {"status": "stub", "design_id": "stub-canva-001",
            "edit_url": "https://www.canva.com/design/stub"}
