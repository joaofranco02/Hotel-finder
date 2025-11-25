"""
Response models for API endpoints.
"""
from typing import Generic, TypeVar, List, Optional
from pydantic import BaseModel, Field

T = TypeVar('T')


class PaginatedResponse(BaseModel, Generic[T]):
    """Generic paginated response model."""
    total: int = Field(..., description="Total number of items")
    offset: int = Field(0, description="Current offset")
    limit: int = Field(..., description="Items per page")
    results: List[T] = Field(..., description="List of results")


class HotelsResponse(BaseModel):
    """Response model for hotels list endpoint."""
    total: int = Field(..., description="Total de hotéis encontrados")
    results: List = Field(..., description="Lista de hotéis")
    
    class Config:
        json_schema_extra = {
            "example": {
                "total": 2,
                "results": [
                    {
                        "id": 1,
                        "nome": "Hotel Plaza",
                        "endereco": "Rua das Flores, 123",
                        "cidade": "Lisboa",
                        "preco_diaria": 150.00
                    },
                    {
                        "id": 2,
                        "nome": "Grand Hotel",
                        "endereco": "Av. Paulista, 1000",
                        "cidade": "São Paulo",
                        "preco_diaria": 200.00
                    }
                ]
            }
        }


class ErrorResponse(BaseModel):
    """Error response model."""
    detail: str = Field(..., description="Error message")
    
    class Config:
        json_schema_extra = {
            "example": {
                "detail": "Hotel não encontrado"
            }
        }


class HealthResponse(BaseModel):
    """Health check response."""
    status: str = Field("ok", description="API status")
    version: str = Field(..., description="API version")
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "ok",
                "version": "1.0.0"
            }
        }
