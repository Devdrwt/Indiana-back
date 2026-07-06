# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api import linkedin, youtube, instagram, tiktok, canva, gemini

app = FastAPI(
    title="Drwintech Platform Backend",
    version="1.0.0",
    description="Intégrations tierces pour la plateforme multi-agent",
)

# CORS pour le dashboard Next.js
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3005",  # port de repli si 3000 est occupé
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes par plateforme
app.include_router(linkedin.router, prefix="/api/linkedin", tags=["LinkedIn"])
app.include_router(youtube.router, prefix="/api/youtube", tags=["YouTube"])
app.include_router(instagram.router, prefix="/api/instagram", tags=["Instagram"])
app.include_router(tiktok.router, prefix="/api/tiktok", tags=["TikTok"])
app.include_router(canva.router, prefix="/api/canva", tags=["Canva"])
app.include_router(gemini.router, prefix="/api/gemini", tags=["Gemini"])


@app.get("/")
def root():
    return {"status": "ok", "service": "Drwintech Platform Backend"}


@app.get("/health")
def health():
    return {"status": "healthy"}


# Lancement : uvicorn main:app --reload --port 8000
