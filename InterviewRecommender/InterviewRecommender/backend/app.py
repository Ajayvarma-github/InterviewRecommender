

"""Starts the Interview Recommender server."""

from pathlib import Path
import sys
import uvicorn

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

# Project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))

# Import backend router
from .backend import router

# Frontend directory
FRONTEND = PROJECT_ROOT / "frontend"

app = FastAPI(
    title="Interview Question Recommender",
    description="AI-powered personalized interview question recommender"
)

# API routes
app.include_router(router, prefix="/api")

# Frontend files
app.mount(
    "/",
    StaticFiles(directory=FRONTEND, html=True),
    name="frontend"
)

if __name__ == "__main__":
    print("Interview Recommender Started!")
    print("Open: http://127.0.0.1:8000")

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000
    )
