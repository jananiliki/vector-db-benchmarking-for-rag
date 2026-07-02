import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.routes import router

ROOT_PATH = os.environ.get("ROOT_PATH", "")
PROJECT_ROOT = Path(__file__).resolve().parents[2]
FRONTEND_PUBLIC = PROJECT_ROOT / "frontend" / "public"
FRONTEND_SRC = PROJECT_ROOT / "frontend" / "src"

app = FastAPI(title="Vector DB Benchmarking for RAG", version="0.1.0", root_path=ROOT_PATH)
app.include_router(router)

if FRONTEND_SRC.exists():
    app.mount("/static", StaticFiles(directory=str(FRONTEND_SRC)), name="static")


@app.get("/health")
def health():
    return {"status": "ok", "service": "Vector DB Benchmarking for RAG"}


@app.get("/lab-ui")
def lab_ui():
    index = FRONTEND_PUBLIC / "index.html"
    if index.exists():
        return FileResponse(index)
    return {"error": "frontend/public/index.html not found"}
