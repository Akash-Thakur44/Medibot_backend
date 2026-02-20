# new create file 

from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.container import orchestrator
import tempfile
import os
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/file", tags=["File"])

@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    session_id: str = "default"
):
    try:
        content = await file.read()
        if len(content) > 20 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="File too large (max 20MB)")
        
        # Simple file type detection by extension
        ext = file.filename.split('.')[-1].lower() if '.' in file.filename else ''
        
        file_type = 'unknown'
        if ext in ['jpg', 'jpeg', 'png', 'gif']:
            file_type = 'image'
        elif ext in ['txt']:
            file_type = 'text'
        elif ext in ['pdf']:
            file_type = 'pdf'
        elif ext in ['doc', 'docx']:
            file_type = 'document'
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{ext}") as tmp:
            tmp.write(content)
            tmp_path = tmp.name
        
        logger.info(f"File uploaded: {file.filename}, type: {file_type}")
        
        result = orchestrator.process_file(tmp_path, file_type, session_id)
        
        try:
            os.unlink(tmp_path)
        except:
            pass
        
        return {
            "filename": file.filename,
            "file_type": file_type,
            "size": len(content),
            "analysis": result
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"File upload error: {e}")
        raise HTTPException(status_code=500, detail=str(e))