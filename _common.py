# backend/_common.py
"""Utilitaires partagés par les routers d'intégration."""
import os
import json
import datetime
from dotenv import load_dotenv

load_dotenv()


def get_env(key: str, default: str | None = None) -> str | None:
    """Lit une variable d'environnement (depuis .env ou l'OS)."""
    return os.getenv(key, default)


def log_call(action: str, payload: dict) -> None:
    """Trace un appel d'intégration en console (stub de dev).

    En production, remplacer par un vrai logger / stockage.
    """
    stamp = datetime.datetime.now().isoformat(timespec="seconds")
    print(f"[{stamp}] {action} :: {json.dumps(payload, ensure_ascii=False)}")
