# backend/api/midjourney.py
# Router non monté par défaut dans main.py.
# Midjourney n'a pas d'API publique officielle : la génération se fait
# manuellement depuis Discord avec les prompts produits par le Designer.
from fastapi import APIRouter
from pydantic import BaseModel
from _common import log_call

router = APIRouter()


class PromptPayload(BaseModel):
    prompt: str


@router.post("/log-prompt")
def log_prompt(payload: PromptPayload):
    """Enregistre un prompt Midjourney (pas d'API publique — usage Discord)."""
    log_call("midjourney.log_prompt", payload.model_dump())
    return {"status": "stub",
            "note": "Copier le prompt dans Discord Midjourney manuellement"}
