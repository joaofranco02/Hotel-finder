"""
Utility functions for data formatting.
"""
from typing import Any, Dict, List


def format_currency(value: float, currency: str = "R$") -> str:
    """
    Format number as currency.
    
    Args:
        value: Numeric value
        currency: Currency symbol (default: R$)
    
    Returns:
        Formatted currency string
    """
    return f"{currency} {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def format_hotel_response(hotel: Dict[str, Any]) -> Dict[str, Any]:
    """
    Format hotel data for API response.
    
    Args:
        hotel: Hotel dictionary
    
    Returns:
        Formatted hotel dictionary
    """
    return {
        "id": int(hotel.get("id", 0)),
        "nome": str(hotel.get("nome", "")),
        "endereco": str(hotel.get("endereco", "")),
        "cidade": str(hotel.get("cidade", "Não especificado")),
        "estado": str(hotel.get("estado", "")),
        "pais": str(hotel.get("pais", "Brasil")),
        "preco_diaria": float(hotel.get("preco_diaria", 0.0)),
        "classificacao": float(hotel.get("classificacao", 0.0)) if hotel.get("classificacao") else None,
        "descricao": str(hotel.get("descricao", "")),
    }


def format_hotels_list(hotels: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Format list of hotels for API response.
    
    Args:
        hotels: List of hotel dictionaries
    
    Returns:
        List of formatted hotel dictionaries
    """
    return [format_hotel_response(hotel) for hotel in hotels]
