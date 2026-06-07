from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from app.database import init_db

settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Supervised AI Intelligence Infrastructure for Humanitarian Operations",
)

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.api.v1.api import api_router
app.include_router(api_router, prefix="/api/v1")


@app.on_event("startup")
async def startup_event():
    """Initialize resources on startup."""
    # Note: In production, use Alembic for migrations
    # await init_db()
    pass


@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "status": "active",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "mode": settings.ENVIRONMENT,
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}
