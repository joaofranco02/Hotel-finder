"""
API dependency injection.
"""
from app.services.hotels_service import HotelsService, get_hotels_service


def get_service() -> HotelsService:
    """
    Dependency for getting hotels service.
    
    Returns:
        HotelsService instance
    """
    return get_hotels_service()
