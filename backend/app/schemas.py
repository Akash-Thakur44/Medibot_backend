from pydantic import BaseModel
from typing import Optional

class AnalyzeRequest(BaseModel):
    text: Optional[str] = None
    #image_path: Optional[str] = None
    session_id: Optional[str] = "default"