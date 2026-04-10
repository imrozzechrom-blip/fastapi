"""
FastAPI entrypoint: CORS, static uploads, and API routers.
Run from backend folder: uvicorn app.main:app --reload
"""
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.routes import category_routes, product_routes, upload_routes, user_routes

# backend/ directory (parent of app/)
BACKEND_ROOT = Path(__file__).resolve().parent.parent
UPLOADS_DIR = BACKEND_ROOT / "uploads"

app = FastAPI(title="FastAPI Relational Shop API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve user-uploaded images and files
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
(UPLOADS_DIR / "images").mkdir(exist_ok=True)
(UPLOADS_DIR / "files").mkdir(exist_ok=True)

app.mount("/uploads", StaticFiles(directory=str(UPLOADS_DIR)), name="uploads")

app.include_router(user_routes.router)
app.include_router(category_routes.router)
app.include_router(product_routes.router)
app.include_router(upload_routes.router)


@app.get("/health")
def health():
    return {"status": "ok"}
