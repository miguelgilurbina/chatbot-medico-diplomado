from fastapi import APIRouter
from app.api.models import HealthResponse
from app.core.config import settings
from datetime import datetime

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """
    Health check endpoint.

    Returns the API status and version information.
    """
    return HealthResponse(
        status="healthy",
        version=settings.VERSION,
        environment=settings.ENVIRONMENT,
        timestamp=datetime.utcnow(),
        services={
            "api": "operational",
            "database": "not_configured",  # Will update when PostgreSQL is connected
            "openai": "operational" if settings.OPENAI_API_KEY else "not_configured",
            "qdrant": "not_configured"  # Will update when Qdrant is connected
        }
    )
