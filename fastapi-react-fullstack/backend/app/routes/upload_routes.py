"""Standalone upload endpoints; returns URLs you can store on Product or elsewhere."""
from fastapi import APIRouter, File, UploadFile

from app.utils.file_handler import save_generic_file, save_image_file

router = APIRouter(prefix="/upload", tags=["upload"])


@router.post("/image")
def upload_image(file: UploadFile = File(...)):
    path = save_image_file(file)
    return {"url": path, "message": "Image uploaded"}


@router.post("/file")
def upload_file(file: UploadFile = File(...)):
    path = save_generic_file(file)
    return {"url": path, "message": "File uploaded"}
