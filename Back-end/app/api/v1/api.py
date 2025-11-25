"""
API v1 router aggregation.
"""
from fastapi import APIRouter
from app.api.v1.endpoints import hotels, health

api_router = APIRouter()

# Include routers
api_router.include_router(health.router, tags=["health"])
api_router.include_router(hotels.router, prefix="/hotels", tags=["hotels"])
