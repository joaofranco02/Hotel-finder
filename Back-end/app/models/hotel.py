"""
Pydantic models for Hotel data validation and serialization.
"""
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class HotelBase(BaseModel):
    """Base schema for Hotel."""
    nome: str = Field(..., description="Nome do hotel", min_length=1)
    endereco: str = Field(..., description="Endereço completo do hotel")
    cidade: str = Field(..., description="Cidade onde o hotel está localizado")
    estado: Optional[str] = Field(None, description="Estado/Região")
    pais: Optional[str] = Field(default="Brasil", description="País")
    preco_diaria: float = Field(..., description="Preço da diária", gt=0)
    classificacao: Optional[float] = Field(None, description="Classificação (estrelas)", ge=0, le=5)
    descricao: Optional[str] = Field(None, description="Descrição do hotel")


class Hotel(HotelBase):
    """Hotel model with ID."""
    id: int = Field(..., description="ID único do hotel")
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": 1,
                "nome": "Hotel Plaza",
                "endereco": "Rua das Flores, 123",
                "cidade": "Lisboa",
                "estado": "Lisboa",
                "pais": "Portugal",
                "preco_diaria": 150.00,
                "classificacao": 4.5,
                "descricao": "Hotel moderno no centro da cidade"
            }
        }
    )


class HotelCreate(HotelBase):
    """Schema for creating a new hotel."""
    pass


class HotelUpdate(BaseModel):
    """Schema for updating a hotel."""
    nome: Optional[str] = None
    endereco: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    pais: Optional[str] = None
    preco_diaria: Optional[float] = Field(None, gt=0)
    classificacao: Optional[float] = Field(None, ge=0, le=5)
    descricao: Optional[str] = None
