"""Models module initialization."""
from app.models.hotel import Hotel, HotelBase, HotelCreate, HotelUpdate
from app.models.response import (
    PaginatedResponse,
    HotelsResponse,
    ErrorResponse,
    HealthResponse
)

__all__ = [
    "Hotel",
    "HotelBase",
    "HotelCreate",
    "HotelUpdate",
    "PaginatedResponse",
    "HotelsResponse",
    "ErrorResponse",
    "HealthResponse",
]
