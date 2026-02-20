"""# backend/app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pathlib import Path
from app.schemas import AnalyzeRequest
from app.api.voice_routes import router as voice_router
from app.core.container import orchestrator
from app.api.image_routes import router as image_router
# ------------------ new import add ------------------
from app.api.file_routes import router as file_router  # new file routes
# -------------------------------------------------------------

env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(dotenv_path=env_path)

app = FastAPI(title="MedAssist AI")

# ------------------ CORS origins update ------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500", 
        "http://localhost:5500", 
        "http://127.0.0.1:5502", 
        "http://localhost:5502",
        "http://127.0.0.1:5501",
        "http://localhost:5501",
        "http://127.0.0.1:3000",  # React development server
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ------------------------------------------------------------------------------------

@app.get("/")
async def root():
    return {"message": "MedAssist AI Backend is running", "status": "healthy"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "MedAssist AI Backend is running"}

# ------------------ Router include ) ------------------
app.include_router(voice_router)
app.include_router(image_router)
app.include_router(file_router)  # new file upload routes
# ------------------------------------------------------------------------------------

@app.post("/analyze")
async def analyze(payload: AnalyzeRequest):
    return orchestrator.process(payload.dict())"""
# backend/app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pathlib import Path
from app.schemas import AnalyzeRequest
from app.api.voice_routes import router as voice_router
from app.core.container import orchestrator
from app.api.image_routes import router as image_router
# ------------------ new import add ------------------
from app.api.file_routes import router as file_router  # new file routes
# -------------------------------------------------------------

env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(dotenv_path=env_path)

app = FastAPI(title="MedAssist AI")

# ------------------ CORS origins update (FIXED) ------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500", 
        "http://localhost:5500", 
        "http://127.0.0.1:5502", 
        "http://localhost:5502",
        "http://127.0.0.1:5501",
        "http://localhost:5501",
        "http://127.0.0.1:3000",  # React development server
        "http://localhost:3000",
        "null",  # ← 🔴 এই line টা যোগ করুন (important for local files)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# -------------------------------------------------------------------

@app.get("/")
async def root():
    return {"message": "MedAssist AI Backend is running", "status": "healthy"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "MedAssist AI Backend is running"}

# ------------------ Test endpoint (NEW) ------------------
@app.get("/test")
async def test():
    """Test endpoint to check all available routes"""
    return {
        "status": "ok",
        "message": "Backend is working",
        "endpoints": {
            "root": "GET /",
            "health": "GET /health",
            "test": "GET /test",
            "analyze": "POST /analyze",
            "voice": "POST /voice/live",
            "image": "POST /image/analyze",
            "file": "POST /file/upload"
        }
    }
# ---------------------------------------------------------

# ------------------ Router include ------------------
app.include_router(voice_router)
app.include_router(image_router)
app.include_router(file_router)  # new file upload routes
# ----------------------------------------------------

@app.post("/analyze")
async def analyze(payload: AnalyzeRequest):
    return orchestrator.process(payload.dict())