"""Gemini API Chat Application - FastAPI Backend"""

import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from google import genai
from pydantic import BaseModel


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3-flash-preview")

client: genai.Client | None = None


# ---------------------------------------------------------------------------
# Lifespan – initialise the GenAI client once on startup
# ---------------------------------------------------------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    global client
    if not GEMINI_API_KEY:
        print("⚠️  WARNING: GEMINI_API_KEY is not set. API calls will fail.")
    else:
        client = genai.Client(api_key=GEMINI_API_KEY)
        print(f"✅ Gemini client initialised (model: {GEMINI_MODEL})")
    yield


# ---------------------------------------------------------------------------
# App
# ---------------------------------------------------------------------------
app = FastAPI(
    title="Gemini Chat API",
    description="A simple chat API powered by Google Gemini",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------
class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
@app.get("/")
async def serve_ui():
    """Serve the chat UI."""
    return FileResponse("static/index.html")


@app.get("/api/health")
async def health():
    """Health-check endpoint (used by Cloud Run)."""
    return {
        "status": "healthy",
        "model": GEMINI_MODEL,
        "api_key_set": bool(GEMINI_API_KEY),
    }


@app.post("/api/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    """Send a message to Gemini and return the response."""
    if not client:
        raise HTTPException(
            status_code=503,
            detail="Gemini client not initialised. Set GEMINI_API_KEY.",
        )

    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=req.message,
        )
        return ChatResponse(response=response.text)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


# ---------------------------------------------------------------------------
# Static files (CSS / JS assets if any)
# ---------------------------------------------------------------------------
app.mount("/static", StaticFiles(directory="static"), name="static")


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn

    port = int(os.environ.get("PORT", 8080))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
