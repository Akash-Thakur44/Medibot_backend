
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.container import orchestrator
import tempfile
import os
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/voice", tags=["Voice"])

@router.post("/live")
async def live_voice(file: UploadFile = File(...)):
    try:
        if not file.content_type.startswith('audio/'):
            raise HTTPException(status_code=400, detail="File must be an audio file")
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            content = await file.read()
            if len(content) > 10 * 1024 * 1024:
                raise HTTPException(status_code=400, detail="Audio file too large (max 10MB)")
            tmp.write(content)
            tmp_path = tmp.name
        
        result = orchestrator.process_voice_audio(tmp_path)
        
        try:
            os.unlink(tmp_path)
        except:
            pass
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Voice processing error: {e}")
        raise HTTPException(status_code=500, detail=str(e))