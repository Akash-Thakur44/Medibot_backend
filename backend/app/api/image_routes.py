# app/api/image_routes.py
from fastapi import APIRouter, UploadFile, File, Form
import shutil
from pathlib import Path
from app.core.ai_orchestrator import AIOrchestrator

router = APIRouter(prefix="/image", tags=["Image"])
orchestrator = AIOrchestrator()

UPLOAD_DIR = Path("data/images")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@router.post("/analyze")
async def analyze_image(
    file: UploadFile = File(...),
    text: str = Form("Analyze this image"),
    session_id: str = Form(None)
):
    image_path = UPLOAD_DIR / file.filename

    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    payload = {
        "text": text,
        "image_path": str(image_path),
        "session_id": session_id
    }

    return orchestrator.process(payload)
