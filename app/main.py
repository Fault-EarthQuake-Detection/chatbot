from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.routers import chat
from app.services.llm_engine import LLMEngine

# -- LIFESPAN EVENT --
# Ini cara modern di FastAPI untuk load model saat server baru nyala
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load model saat startup
    LLMEngine.get_model()
    yield
    # (Clean up code here if needed)

app = FastAPI(
    title="GeoValid AI API (Modular)",
    version="1.0.0",
    lifespan=lifespan
)

# Include Router
app.include_router(chat.router)

@app.get("/")
def home():
    return {"status": "GeoValid Modular API is Running", "docs_url": "/docs"}