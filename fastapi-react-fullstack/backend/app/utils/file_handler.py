"""
Save uploaded images and generic files under uploads/ and return URL paths
served by StaticFiles at /uploads.
"""
import uuid
from pathlib import Path

from fastapi import UploadFile

# Project root is backend/ when running uvicorn from backend with app.main:app
UPLOAD_ROOT = Path(__file__).resolve().parent.parent.parent
IMAGES_DIR = UPLOAD_ROOT / "uploads" / "images"
FILES_DIR = UPLOAD_ROOT / "uploads" / "files"

ALLOWED_IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
ALLOWED_FILE_EXT = {".pdf", ".txt", ".zip", ".doc", ".docx", ".csv"}


def _ensure_dirs() -> None:
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    FILES_DIR.mkdir(parents=True, exist_ok=True)


def _suffix(filename: str) -> str:
    return Path(filename).suffix.lower()


def save_image_file(file: UploadFile) -> str:
    """Store image and return public path e.g. /uploads/images/<uuid>.png"""
    _ensure_dirs()
    ext = _suffix(file.filename or "")
    if ext not in ALLOWED_IMAGE_EXT:
        ext = ".png"
    name = f"{uuid.uuid4().hex}{ext}"
    dest = IMAGES_DIR / name
    content = file.file.read()
    dest.write_bytes(content)
    return f"/uploads/images/{name}"


def save_generic_file(file: UploadFile) -> str:
    """Store arbitrary allowed file and return public path."""
    _ensure_dirs()
    ext = _suffix(file.filename or "") or ".bin"
    if ext not in ALLOWED_FILE_EXT:
        ext = ".bin"
    name = f"{uuid.uuid4().hex}{ext}"
    dest = FILES_DIR / name
    content = file.file.read()
    dest.write_bytes(content)
    return f"/uploads/files/{name}"
