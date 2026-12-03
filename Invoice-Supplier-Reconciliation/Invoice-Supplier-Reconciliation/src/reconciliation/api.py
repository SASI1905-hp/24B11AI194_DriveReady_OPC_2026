from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .database.db import init_db

@asynccontextmanager
async def lifespan(app):
    init_db()
    yield

app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins,
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/health")
def health():
    return {"status": "ok", "app": settings.app_name}

# Add validated CRUD routes and repository-backed persistence here.
# The domain schemas and deterministic matching service are provided as the first milestone.
