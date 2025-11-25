"""
Health check endpoints.
"""
from fastapi import APIRouter
from app.models.response import HealthResponse
from app.core.config import get_settings

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["health"])
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        Health status and API version
    """
    settings = get_settings()
    return {
        "status": "ok",
        "version": settings.VERSION
    }


@router.get("/", tags=["health"])
async def root():
    """
    Root endpoint.
    
    Returns:
        Welcome message
    """
    settings = get_settings()
    return {
        "message": f"Welcome to {settings.PROJECT_NAME}",
        "version": settings.VERSION,
        "docs": "/docs"
    }
